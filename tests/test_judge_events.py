"""Offline tests for the browser reservation ledger. No live account is used."""

import hashlib
import io
import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr
from pathlib import Path
from threading import Barrier
from unittest.mock import patch

from scripts import judge_events as events
from scripts.judgments import fnv1a, judge_lock


def digest(code):
    return hashlib.sha256(code.encode()).hexdigest()


def entry(number=1, code="a"):
    raw = code.encode()
    return [number, "example", len(raw), fnv1a(raw), code]


class JudgeEventTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "judgments.json").write_text("{}", encoding="utf-8")

    def reserve(self, number=1, code="a"):
        return events.reserve(self.root, [entry(number, code)], 1)

    def claim(self, number=1, code="a"):
        return self.reserve(number, code)[0]["token"]

    def state(self):
        return events.read_state(self.root)

    def metrics(self, number=1, code="a"):
        return events.metrics(self.state(), number, digest(code))

    def finish(self, number=1, code="a"):
        with judge_lock(self.root):
            events.finish(self.root, {str(number): {"source_sha256": digest(code)}})

    def test_concurrent_workers_cannot_claim_the_same_problem(self):
        start = Barrier(2)

        def worker(_):
            start.wait(timeout=5)
            return events.reserve(self.root, [entry(1), entry(1), entry(2)], 1)

        with ThreadPoolExecutor(max_workers=2) as workers:
            results = list(workers.map(worker, range(2)))
        self.assertCountEqual([result[0]["entry"][0] for result in results], [1, 2])
        self.assertNotEqual(results[0][0]["token"], results[1][0]["token"])
        self.assertEqual(self.reserve(code="changed"), [])
        self.assertEqual(set(self.state()["jobs"]), {"1", "2"})

    def test_expired_cooldown_requires_history_with_the_original_token(self):
        token = self.claim()
        with patch.object(events.time, "time", return_value=100) as clock:
            events.main(["1", token, "rate_limit", "--wait", "30"], self.root)
            clock.return_value = 129
            events.observe(self.root, 1, token, "rate_limit", wait=30)
            self.assertEqual(self.state()["retry_at"], 130)
            with self.assertRaisesRegex(ValueError, "cooldown"):
                self.reserve(2)
            for status in ("resumed", "history_empty"):
                with self.assertRaisesRegex(ValueError, "not elapsed"):
                    events.observe(self.root, 1, token, status)

            clock.return_value = 130
            self.assertEqual(self.reserve(), [])
            self.assertEqual(self.reserve(code="b"), [])
            self.claim(2)
            events.main(["1", token, "history_empty"], self.root)
            fresh = self.claim()
            self.assertNotEqual(token, fresh)
            with self.assertRaisesRegex(ValueError, "superseded"):
                events.observe(self.root, 1, token, "history_empty")
            self.assertEqual(self.reserve(), [])

    def test_manual_pauses_require_resume_and_a_separate_history_check(self):
        for number, pause in enumerate(("captcha", "rate_limit"), 1):
            with self.subTest(pause=pause):
                token = self.claim(number)
                events.observe(self.root, number, token, pause)
                with self.assertRaisesRegex(ValueError, "prompt"):
                    self.reserve(3)
                with self.assertRaisesRegex(ValueError, "Cannot move"):
                    events.observe(self.root, number, token, "history_empty")
                events.observe(self.root, number, token, "resumed")
                self.assertFalse(self.state()["blocked"])
                self.assertEqual(self.reserve(number), [])
                for status in ("released", "submitted"):
                    with self.assertRaisesRegex(ValueError, "Cannot move"):
                        events.observe(self.root, number, token, status)
                events.observe(self.root, number, token, "history_empty")
                self.assertNotEqual(token, self.claim(number))

    def test_overlapping_cooldowns_and_prompts_maintain_independent_blocks(self):
        tokens = {n: self.claim(n) for n in range(1, 6)}
        with patch.object(events.time, "time", return_value=10) as clock:
            events.observe(self.root, 1, tokens[1], "rate_limit", wait=60)
            events.observe(self.root, 2, tokens[2], "rate_limit", wait=15)
            events.observe(self.root, 3, tokens[3], "captcha")
            events.observe(self.root, 4, tokens[4], "rate_limit")
            events.observe(self.root, 3, tokens[3], "resumed")
            self.finish(5)
            self.assertTrue(self.state()["blocked"])
            events.observe(self.root, 4, tokens[4], "resumed")
            self.assertFalse(self.state()["blocked"])
            self.assertEqual(self.state()["retry_at"], 70)
            clock.return_value = 25
            events.observe(self.root, 2, tokens[2], "history_empty")
            with self.assertRaisesRegex(ValueError, "cooldown"):
                self.reserve(2)
            clock.return_value = 70
            self.assertEqual(self.reserve(1), [])
            self.assertNotEqual(tokens[2], self.claim(2))

    def test_timeout_cannot_be_released_or_retried_blindly(self):
        token = self.claim()
        events.observe(self.root, 1, token, "submitted")
        events.observe(self.root, 1, token, "unknown")
        events.observe(self.root, 1, token, "unknown")
        self.assertEqual(len(self.state()["events"]), 2)
        self.assertEqual(self.reserve(), [])
        self.assertEqual(self.reserve(code="b"), [])
        for status in ("submitted", "released", "sample_failed"):
            with self.assertRaisesRegex(ValueError, "Cannot move"):
                events.observe(self.root, 1, token, status)
        events.observe(self.root, 1, token, "history_empty")
        fresh = self.claim()
        events.observe(self.root, 1, fresh, "submitted")
        self.assertEqual(self.metrics(), {"attempts": 1, "fixes": 0})

    def test_failure_requires_a_new_revision_even_after_release(self):
        for number, failure in enumerate(sorted(events.FAILURES | {"sample_failed"}), 1):
            with self.subTest(failure=failure):
                token = self.claim(number)
                events.observe(self.root, number, token, failure)
                events.observe(self.root, number, token, failure)
                self.assertEqual(self.reserve(number), [])
                with self.assertRaisesRegex(ValueError, "Cannot move"):
                    events.observe(self.root, number, token, "history_empty")
                revised = self.claim(number, "b")
                events.observe(self.root, number, revised, "released")
                self.assertEqual(self.reserve(number), [])
                self.assertNotEqual(revised, self.claim(number, "b"))

    def test_history_verdict_and_metrics_count_only_official_attempts(self):
        token = self.claim()
        events.observe(self.root, 1, token, "sample_failed")
        token = self.claim(code="b")
        for status in ("submitted", "unknown", "captcha", "resumed", "WA", "WA"):
            events.observe(self.root, 1, token, status)
        token = self.claim(code="c")
        events.observe(self.root, 1, token, "TLE")
        events.observe(self.root, 2, self.claim(2), "RE")
        token = self.claim(code="d")
        for status in ("submitted", "rate_limit", "resumed"):
            events.observe(self.root, 1, token, status)
        self.assertEqual(self.metrics(code="d"), {"attempts": 3, "fixes": 2})
        self.assertEqual(self.metrics(code="c"), {})
        self.finish(code="d")
        self.finish(code="d")
        self.assertEqual([e["status"] for e in self.state()["events"]].count("Accepted"), 1)
        self.assertEqual(self.metrics(code="d"), {})
        self.assertEqual(self.reserve(code="d"), [])
        events.observe(self.root, 1, self.claim(code="e"), "submitted")
        self.assertEqual(self.metrics(code="e"), {"attempts": 1, "fixes": 0})

    def test_missing_observations_do_not_invent_first_pass_statistics(self):
        self.assertEqual(self.metrics(), {})
        self.finish()
        self.assertEqual(self.state()["events"], [])
        token = self.claim()
        self.assertEqual(self.metrics(), {})
        events.observe(self.root, 1, token, "submitted")
        events.observe(self.root, 1, token, "history_empty")
        self.assertEqual(self.metrics(), {})
        replacement = self.claim()
        events.observe(self.root, 1, replacement, "unknown")
        self.assertEqual(self.metrics(), {})
        self.finish(code="other")
        self.assertEqual(self.state()["jobs"]["1"]["status"], "unknown")

    def test_accepted_index_and_pending_publication_are_respected(self):
        public = {"1": {"date": "2026-01-01", "testcases": 1, "source_sha256": digest("a")}}
        (self.root / "judgments.json").write_text(json.dumps(public), encoding="utf-8")
        self.assertEqual(self.reserve(), [])
        token = self.claim(code="new")
        (self.root / ".judge/pending.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "replay"):
            self.reserve(2)
        with self.assertRaisesRegex(ValueError, "replay"):
            events.observe(self.root, 1, token, "submitted")
        self.assertEqual(self.state()["events"], [])

    def test_invalid_cli_events_leave_the_reservation_unchanged(self):
        token = self.claim()
        for args in (["captcha", "--wait", "10"], ["rate_limit", "--wait", "0"], ["resumed"]):
            with self.subTest(args=args), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    events.main(["1", token, *args], self.root)
                self.assertEqual(error.exception.code, 2)
        self.assertEqual(self.state()["jobs"]["1"]["status"], "claimed")
        self.assertEqual(self.state()["events"], [])
