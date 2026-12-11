import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from scripts import judgments
from scripts.record_judgments import record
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

    def save(self, rows):
        path = self.root / f"{rows[0][0]}.json"
        path.write_text(json.dumps(rows))
        record(path, "2026-12-12", self.root)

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
