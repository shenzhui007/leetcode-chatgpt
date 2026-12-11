import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from scripts import catalog, judge_events, judgments
from scripts.record_judgments import record, record_browser
from scripts.solutions import discover
from scripts.submission_queue import submission_queue


class JudgmentTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "docs").mkdir()
        (self.root / "judgments.json").write_text("{}")
        (self.root / "progress.json").write_text(json.dumps({
            "batches": [{"ranges": [[1, 2]], "notes": "docs/example.md"}],
        }))
        (self.root / "docs/example.md").write_text(
            "[1. A](https://leetcode.com/problems/a/)\n[2. B](https://leetcode.com/problems/b/)"
        )
        for name in ("1. A", "2. B"):
            (self.root / name).write_text("class Solution: pass\n")
        self.rows = []
        for number, slug, size, fingerprint, _ in submission_queue(1, 2, self.root):
            self.rows.append([number, "2 / 2", slug, str(number), fingerprint, size])

    def save(self, rows, date="2026-12-12"):
        path = self.root / f"{rows[0][0]}.json"
        path.write_text(json.dumps(rows))
        record(path, date, self.root)

    def test_checkout_without_private_receipts(self):
        self.save(self.rows[:1])
        (self.root / "judge-results.local.json").unlink()
        self.assertEqual([row[0] for row in submission_queue(1, 2, self.root)], [2])
        self.save(self.rows[1:])
        self.assertEqual(submission_queue(1, 2, self.root), [])
        self.assertEqual(len(judgments.load_accepted(self.root)), 2)
        report = (self.root / "docs/online-judge.md").read_text()
        self.assertEqual(report.count("| Accepted |"), 2)
        self.assertNotIn("/submissions/", report)
        self.assertNotIn("/submissions/", (self.root / "judgments.json").read_text())

    def test_concurrent_writers(self):
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(self.save, [[row] for row in self.rows]))
        self.assertEqual(submission_queue(1, 2, self.root), [])
        self.assertEqual(len(json.loads((self.root / "judge-results.local.json").read_text())), 2)

    def test_interrupted_publication_replays_on_retry(self):
        original = judgments.atomic_write

        def interrupt(path, *args, **kwargs):
            if path.name == "judgments.json":
                raise OSError("simulated write failure")
            original(path, *args, **kwargs)

        with patch.object(judgments, "atomic_write", interrupt):
            with self.assertRaises(OSError):
                self.save(self.rows[:1])
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            submission_queue(1, 2, self.root)
        self.save(self.rows[1:])
        self.assertEqual(submission_queue(1, 2, self.root), [])

    def test_changed_code_needs_new_verdict(self):
        self.save(self.rows)
        (self.root / "1. A").write_text("class Solution: value = 1\n")
        current = judgments.current_accepted(judgments.load_accepted(self.root), discover(self.root))
        self.assertEqual(set(current), {2})
        self.assertEqual([row[0] for row in submission_queue(1, 2, self.root)], [1])
        self.assertNotEqual(judgments.render_report(current), (self.root / "docs/online-judge.md").read_text())

    def test_invalid_receipt_rejects_entire_batch(self):
        for index, value in ((1, "1/2"), (2, "a"), (3, "bad"), (4, "bad"), (5, 0)):
            rows = [row.copy() for row in self.rows]
            rows[1][index] = value
            with self.assertRaises(ValueError):
                self.save(rows)
            self.assertEqual(judgments.load_accepted(self.root), {})

    def test_missing_or_private_ledger_fails_closed(self):
        ledger = self.root / "judgments.json"
        ledger.unlink()
        with self.assertRaisesRegex(ValueError, "Restore"):
            submission_queue(1, 2, self.root)
        ledger.write_text('{"1": {"submission_url": "private"}}')
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            self.save(self.rows)

    def test_legacy_problem_uses_catalog_without_batch_notes(self):
        (self.root / "progress.json").write_text(json.dumps({
            "batches": [], "legacy_tests": [{"ranges": [[1, 2]], "tests": "tests/example.py"}],
        }))
        (self.root / "catalog.csv").write_text(
            "id,slug,difficulty,topics,added\n1,a,Easy,Array,2024-02-29\n2,b,Medium,Tree,\n"
        )
        self.save(self.rows[:1])
        self.assertEqual([row[0] for row in submission_queue(1, 2, self.root)], [2])

    def test_receipt_replay_keeps_metrics_and_finishes_reservation_once(self):
        job = judge_events.reserve(self.root, submission_queue(1, 1, self.root), 1)[0]
        judge_events.observe(self.root, 1, job["token"], "submitted")
        judge_events.observe(self.root, 1, job["token"], "WA")
        (self.root / "1. A").write_text("class Solution: value = 2\n")
        entry = submission_queue(1, 1, self.root)
        job = judge_events.reserve(self.root, entry, 1)[0]
        judge_events.observe(self.root, 1, job["token"], "submitted")
        number, slug, size, fingerprint, _ = entry[0]
        metrics = {"runtime_ms": 0, "memory_mb": 14.25}
        row = [number, "3/3", slug, "456", fingerprint, size, metrics]

        with patch.object(judge_events, "finish", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                self.save([row])
        record(None, None, self.root)
        self.assertFalse((self.root / ".judge/pending.json").exists())
        public = judgments.load_accepted(self.root)["1"]
        for field, value in {**metrics, "attempts": 2, "fixes": 1}.items():
            self.assertEqual(public[field], value)
        report = (self.root / "docs/online-judge.md").read_text(encoding="utf-8")
        self.assertIn("| 1 | 2 | 1 | 0 | 14.25 |", report)
        events = judge_events.read_state(self.root)["events"]
        self.assertEqual([event["status"] for event in events], ["submitted", "WA", "submitted", "Accepted"])

        files = ("judge-results.local.json", "judgments.json", "docs/online-judge.md", ".judge/queue.json")
        before = {name: (self.root / name).read_bytes() for name in files}
        record(None, None, self.root)
        self.save([row[:-1]])
        for name, content in before.items():
            self.assertEqual((self.root / name).read_bytes(), content, name)

        # A fresh checkout retains public measurements but no local receipts.
        (self.root / "judge-results.local.json").unlink()
        self.save([row[:-1]])
        self.assertEqual(judgments.load_accepted(self.root)["1"], public)

    def test_new_version_does_not_inherit_timing(self):
        self.save([[*self.rows[0], {"runtime_ms": 0, "memory_mb": 14.25}]])
        (self.root / "1. A").write_text("class Solution: value = 3\n")
        number, slug, size, fingerprint, _ = submission_queue(1, 1, self.root)[0]
        self.save([[number, "3/3", slug, "457", fingerprint, size]])
        self.assertEqual(set(judgments.load_accepted(self.root)["1"]), {"date", "testcases", "source_sha256"})

    def test_invalid_performance_rejects_entire_batch(self):
        for metrics in (
            {"runtime_ms": -1}, {"runtime_ms": True}, {"runtime_ms": float("inf")},
            {"memory_mb": "14.25"}, {"memory_mb": float("nan")}, {"memory_mb": None},
            {"attempts": 1, "fixes": 0}, {"submission_url": "private"}, [],
        ):
            with self.subTest(metrics=metrics):
                with self.assertRaises(ValueError):
                    self.save([self.rows[0], [*self.rows[1], metrics]])
                self.assertEqual(judgments.load_accepted(self.root), {})
                self.assertFalse((self.root / "judge-results.local.json").exists())
                self.assertFalse((self.root / ".judge/pending.json").exists())

    def test_public_ledger_requires_consistent_metrics(self):
        self.save(self.rows[:1])
        entry = judgments.load_accepted(self.root)["1"]
        for fields in (
            {"attempts": 2}, {"fixes": 0}, {"attempts": 0, "fixes": 0},
            {"attempts": 1, "fixes": 1}, {"attempts": 2, "fixes": -1},
            {"attempts": True, "fixes": 0}, {"attempts": 1, "fixes": False},
            {"runtime_ms": False}, {"memory_mb": -0.01}, {"memory_mb": float("inf")},
        ):
            with self.subTest(fields=fields):
                (self.root / "judgments.json").write_text(json.dumps({"1": {**entry, **fields}}))
                with self.assertRaises(ValueError):
                    judgments.load_accepted(self.root)

    def test_receipt_and_public_dates_require_canonical_calendar_days(self):
        self.save(self.rows[:1], "2024-02-29")
        entry = judgments.load_accepted(self.root)["1"]
        self.assertEqual(entry["date"], "2024-02-29")
        ledger = self.root / "judgments.json"
        for date in ("2023-02-29", "2024-02-30", "20240229", "2024-W09-4", "2024-02-29T00:00:00"):
            with self.subTest(date=date):
                ledger.write_text("{}")
                with self.assertRaises(ValueError):
                    self.save(self.rows[1:], date)
                self.assertEqual(judgments.load_accepted(self.root), {})
                ledger.write_text(json.dumps({"1": {**entry, "date": date}}))
                with self.assertRaises(ValueError):
                    judgments.load_accepted(self.root)
                (self.root / "catalog.csv").write_text(
                    f"id,slug,difficulty,topics,added\n1,a,Easy,Array,{date}\n"
                )
                with self.assertRaises(ValueError):
                    catalog.load_catalog(self.root)
                (self.root / "catalog.csv").unlink()

    def test_public_digest_requires_a_hex_string(self):
        self.save(self.rows[:1])
        entry = judgments.load_accepted(self.root)["1"]
        for digest in (int("1" * 64), "f" * 63, "g" * 64):
            with self.subTest(digest=digest):
                entry["source_sha256"] = digest
                (self.root / "judgments.json").write_text(json.dumps({"1": entry}))
                with self.assertRaises(ValueError):
                    judgments.load_accepted(self.root)

    def test_duplicate_public_keys_are_never_silently_overwritten(self):
        self.save(self.rows[:1])
        entry = json.dumps(judgments.load_accepted(self.root)["1"])
        for raw in ('{"1": ' + entry + ', "1": ' + entry + '}',
                    '{"1": {"testcases": 1, ' + entry[1:] + '}'):
            with self.subTest(raw=raw):
                (self.root / "judgments.json").write_text(raw)
                with self.assertRaisesRegex(ValueError, "Duplicate"):
                    judgments.load_accepted(self.root)

    def test_browser_result_is_bound_to_its_claim(self):
        job = judge_events.reserve(self.root, submission_queue(1, 2, self.root), 1)[0]
        result = {"id": 1, "token": job["token"], "submitted": True, "status": "Accepted"}
        for bad in ({"token": "old"}, {"receipt": self.rows[1]}, {"receipt": [1, "1/2", *self.rows[0][2:]]}):
            with self.assertRaises(ValueError):
                record_browser({**result, **bad}, "2026-12-12", self.root)
            self.assertEqual(judge_events.read_state(self.root)["jobs"]["1"]["status"], "claimed")
        result["receipt"] = self.rows[0] + [{"runtime_ms": 2.0}]
        for _ in range(2):
            record_browser(result, "2026-12-12", self.root)
        self.assertEqual(judgments.load_accepted(self.root)["1"]["attempts"], 1)
        self.assertEqual(len(judge_events.read_state(self.root)["events"]), 2)

    def test_uncertain_browser_submit_requires_history_review(self):
        job = judge_events.reserve(self.root, submission_queue(1, 2, self.root), 1)[0]
        result = {"id": 1, "token": job["token"], "submitted": True, "status": "unknown", "history": "empty"}
        record_browser(result, "2026-12-12", self.root)
        self.assertEqual(submission_queue(1, 1, self.root, ready_only=True), [])
        self.assertEqual(len(submission_queue(1, 1, self.root)), 1)
        self.assertEqual(judgments.load_accepted(self.root), {})
