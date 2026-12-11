import tempfile
import unittest
from pathlib import Path

from scripts.solutions import check, discover, group_name, missing


class CatalogTests(unittest.TestCase):
    def test_all_repository_solutions_compile(self):
        errors = check(discover())
        self.assertEqual(errors, [], "\n".join(errors))

    def test_discovery_and_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            group = root / "0001~0100"
            group.mkdir()
            (group / "1. First").write_text("class Solution: pass\n")
            (group / "3. Third").write_text("class Solution: pass\n")
            (root / "105. Root-level historical solution").write_text("class Solution: pass\n")
            (root / "README.md").write_text("not a solution")
            other = root / "docs"
            other.mkdir()
            (other / "2. Documentation").write_text("not a solution")
            problems = discover(root)
            self.assertEqual([p.number for p in problems], [1, 3, 105])
            self.assertEqual(missing(problems, 1, 4), [2, 4])
            self.assertEqual(check(problems), [])

    def test_duplicate_range_and_syntax_errors(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            group = root / "0101~0200"
            group.mkdir()
            (root / "1. Original").write_text("class Solution: pass\n")
            (group / "1. Duplicate").write_text("not valid python!")
            errors = check(discover(root))
            self.assertEqual(len(errors), 3)
            self.assertTrue(any("Duplicate" in error for error in errors))
            self.assertTrue(any("outside folder range" in error for error in errors))
            self.assertTrue(any("invalid syntax" in error for error in errors))

    def test_groups(self):
        self.assertEqual(group_name(100), "0001~0100")
        self.assertEqual(group_name(101), "0101~0200")
        self.assertEqual(group_name(2610), "2601~2700")


if __name__ == "__main__":
    unittest.main()
