import unittest

from scripts.maintenance import (
    BEGIN, END, load_progress, render_progress, uncovered_ids,
    updated_readme, validate_progress,
)
from scripts.solutions import ROOT, discover


class MaintenanceTests(unittest.TestCase):
    def test_live_progress(self):
        progress = load_progress()
        self.assertEqual(validate_progress(progress, discover()), [])
        before = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(updated_readme(before, progress, discover()), before)

    def test_ledger_rejects_unclassified_frontier(self):
        progress = load_progress()
        problems = discover()
        classified = {p.number for p in problems} | {int(n) for n in progress["excluded"]}
        candidate = progress["reviewed_through"] + 1
        while candidate in classified:
            candidate += 1
        progress["reviewed_through"] = candidate
        self.assertTrue(any("Unclassified IDs" in error for error in validate_progress(progress, problems)))

    def test_ledger_rejects_duplicate_and_missing_ids(self):
        progress = load_progress()
        progress["batches"].append(progress["batches"][0])
        progress["batches"].append({"ranges": [[99999, 99999]], "notes": "missing.md", "tests": "missing.py"})
        errors = validate_progress(progress, discover())
        for phrase in ("Duplicate locally tested", "without solution files", "Missing batch notes", "Missing batch test file"):
            self.assertTrue(any(phrase in error for error in errors), errors)

    def test_uncovered_ids(self):
        self.assertEqual(uncovered_ids({2, 4}, {3, 6}, 1, 7), [1, 5, 7])
        self.assertEqual(uncovered_ids({1, 2}, set(), 1, 2), [])

    def test_readme_replacement_is_scoped_and_idempotent(self):
        progress = load_progress()
        problems = discover()
        old = f"# Title\n\n{BEGIN}\nstale\n{END}\n\nKeep this section.\n"
        new = updated_readme(old, progress, problems)
        self.assertIn(render_progress(progress, problems), new)
        self.assertTrue(new.startswith("# Title\n\n"))
        self.assertTrue(new.endswith("\n\nKeep this section.\n"))
        self.assertEqual(updated_readme(new, progress, problems), new)

    def test_exclusion_requires_evidence(self):
        progress = load_progress()
        progress["excluded"]["99999"] = {"reason": "unknown"}
        errors = validate_progress(progress, discover())
        self.assertTrue(any("supported reason and source" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
