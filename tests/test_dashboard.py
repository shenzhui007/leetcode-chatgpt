"""Regression tests for the generated GitHub navigation pages."""

import json
import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from scripts.catalog import load_catalog, test_groups
from scripts.dashboard import render_batches, render_complexities, render_dashboard, render_topics
from scripts.solutions import ROOT, Problem, discover


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.problems = [
            Problem(105, "Root file", Path("/repo/105. Root file")),
            Problem(1, "A # (B)?", Path("/repo/0001~0100/1. A # (B)?")),
            Problem(3, "Three", Path("/repo/0001~0100/3. Three")),
        ]
        self.metadata = {
            1: {"difficulty": "Easy", "topics": "Array|Hash Table", "added": "2023-01-02"},
            3: {"difficulty": "Easy", "topics": "Array", "added": "2023-01-09"},
            105: {"difficulty": "Hard", "topics": "Heap (Priority Queue)|Array", "added": ""},
        }
        self.progress = {
            "reviewed_through": 100,
            "legacy_tests": [{"ranges": [[1, 1]], "tests": "tests/old.py"}],
            "batches": [{"ranges": [[3, 3], [105, 105]], "tests": "tests/new.py", "notes": "docs/notes.md"}],
        }

    def test_coverage_is_relative_to_current_solutions_only(self):
        self.progress["legacy_tests"] = []
        current = {3: {"date": "2026-04-17"}, 9999: {"date": "2025-12-01"}}
        summary = render_dashboard(self.progress, self.problems, self.metadata, current)
        self.assertIn("| Easy | 2 | 1 (50.0%) | 1 (50.0%) |", summary)
        self.assertIn("| Medium | 0 | — | — |", summary)
        self.assertIn("| Total | 3 | 2 (66.7%) | 1 (33.3%) |", summary)
        self.assertIn("First-attempt success is unknown", summary)
        self.assertIn("[Complexity](docs/complexity.md)", summary)
        self.assertNotIn("Median", summary)
        self.assertNotIn("2025-12", summary)
        self.assertIn("| 2023-01 | 2 | 0 |", summary)
        self.assertIn("| 2026-04-17 | 0 | 1 |", summary)
        self.assertIn("| No Git date yet | 1 | — |", summary)
        self.assertFalse(summary.endswith("\n"))

    def test_optional_fields_each_have_independent_denominators(self):
        current = {
            1: {"date": "2026-01-01", "attempts": 1, "fixes": 0, "runtime_ms": 0},
            3: {"date": "2026-01-02", "attempts": 3, "fixes": 2, "runtime_ms": 9},
            105: {"date": "2026-01-03", "memory_mb": 14.5},
        }
        summary = render_dashboard(self.progress, self.problems, self.metadata, current)
        self.assertIn("3 (100.0%)", summary)
        self.assertIn("1 of 2 (50.0%) passed on the first tracked submission", summary)
        self.assertIn("fixes after failures total 2 (n = 2)", summary)
        self.assertIn("Median runtime was 4.5 ms (n = 2)", summary)
        self.assertIn("Median memory use was 14.5 MB (n = 1)", summary)

    def test_topics_link_to_the_actual_files_in_numeric_order(self):
        result = render_topics(self.problems, self.metadata)
        self.assertEqual(render_topics(reversed(self.problems), self.metadata), result)
        self.assertIn("[Heap (Priority Queue) (1)](#heap-priority-queue)", result)
        self.assertIn("[1](../0001~0100/1.%20A%20%23%20%28B%29%3F)", result)
        self.assertEqual(result.count("[105](../105.%20Root%20file)"), 2)
        self.assertLess(result.index("[1]"), result.index("[3]"))
        self.assertNotIn("/repo/", result)

    def test_batch_counts_use_ids_and_include_historical_tests(self):
        result = render_batches(self.progress)
        self.assertIn("| 0001–0100 | 2 | [old](../tests/old.py) |", result)
        self.assertIn("| 0101–0200 | 1 | — |", result)
        self.assertIn("| [3, 105](notes.md) | 2 | [Tests](../tests/new.py) |", result)
        self.assertIn("| **Total** | **3** |", result)

    def test_complexities_sort_rows_and_keep_literal_pipe_characters(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "docs").mkdir()
            (root / "docs/notes.md").write_text(
                "| [105. Root file](https://leetcode.com/problems/root-file/) | Hard | DP | "
                "Output-dependent | State cache |\n"
                "| [3. Three](https://leetcode.com/problems/three/) | Easy | Count | "
                r"O(|s1|*|s2|) | O(\|s2\|) |" "\n",
                encoding="utf-8",
            )
            result = render_complexities(root, self.progress)
        self.assertIn("**2 of 3**", result)
        self.assertIn("missing for **1**.", result)
        self.assertIn(r"`O(\|s1\|*\|s2\|)` | `O(\|s2\|)` | [Notes](notes.md)", result)
        self.assertLess(result.index("[3. Three]"), result.index("[105. Root file]"))
        self.assertIn("`Output-dependent` | `State cache`", result)
        self.assertTrue(result.endswith("\n"))

    def test_misplaced_complexity_rows_are_rejected(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "docs").mkdir()
            (root / "docs/notes.md").write_text(
                "| [42. Other](https://leetcode.com/problems/other/) | Hard | DP | O(n) | O(n) |\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "misplaced problem 42"):
                render_complexities(root, self.progress)

    def test_live_complexity_links_match_catalog_and_batch(self):
        progress = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))
        metadata = load_catalog(ROOT)
        result = render_complexities(ROOT, progress)
        links = re.findall(
            r"\| \[(\d+)\. [^\]]+\]\(https://leetcode\.com/problems/([a-z0-9-]+)/?\).*?\[Notes\]\(([^)]+)\)",
            result,
        )
        expected = [
            (str(n), metadata[n]["slug"], Path(batch["notes"]).relative_to("docs").as_posix())
            for batch in test_groups(progress)
            for first, last in batch["ranges"]
            for n in range(first, last + 1)
        ]
        self.assertCountEqual(links, expected)

    def test_each_live_topic_links_to_the_matching_source(self):
        problems = discover()
        metadata = load_catalog(ROOT)
        text = render_topics(problems, metadata)
        actual = re.findall(r"\[(\d+)\]\(([^)]+)\)", text)
        expected = [
            (str(p.number), p.path.relative_to(ROOT).as_posix())
            for p in problems
            for _ in set(metadata[p.number]["topics"].split("|"))
        ]
        self.assertCountEqual([(n, unquote(url).removeprefix("../")) for n, url in actual], expected)


if __name__ == "__main__":
    unittest.main()
