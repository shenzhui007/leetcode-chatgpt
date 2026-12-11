import unittest
from collections import Counter

from tests.helpers import load_solution


class Legacy2601To2700Tests(unittest.TestCase):
    def test_2610(self):
        solve = load_solution(2610)().findMatrix
        for nums in [[1, 3, 4, 1, 2, 3, 1], [1, 1, 1], [1, 2, 3], [2, 1, 2, 3, 1] * 40]:
            original = nums.copy()
            result = solve(nums)
            self.assertEqual(nums, original)
            self.assertEqual(len(result), max(Counter(nums).values()))
            self.assertTrue(all(len(row) == len(set(row)) for row in result))
            self.assertCountEqual([value for row in result for value in row], nums)
