import unittest
from itertools import product

from tests.helpers import load_solution


class Batch1431To1440Tests(unittest.TestCase):
    def test_1431(self):
        solve = load_solution(1431)().kidsWithCandies
        self.assertEqual(solve([2, 3, 5, 1, 3], 3), [True, True, True, False, True])

    def test_1432(self):
        solve = load_solution(1432)().maxDiff
        for n in (1, 9, 555, 1101057, 9288):
            digits = str(n)
            choices = [digits.replace(a, b) for a in set(digits) for b in '0123456789']
            valid = [int(choice) for choice in choices if choice[0] != '0']
            self.assertEqual(solve(n), max(valid) - min(valid))

    def test_1433(self):
        solve = load_solution(1433)().checkIfCanBreak
        self.assertTrue(solve('abc', 'xya'))
        self.assertFalse(solve('abe', 'acd'))

    def test_1434(self):
        solve = load_solution(1434)().numberWays
        for hats in ([[3, 4], [4, 5], [5]], [[1], [1]], [[1, 2, 3]] * 3):
            expected = sum(len(set(assignment)) == len(hats) for assignment in product(*hats))
            self.assertEqual(solve(hats), expected)

    def test_1436(self):
        solve = load_solution(1436)().destCity
        self.assertEqual(solve([['B', 'C'], ['D', 'B'], ['C', 'A']]), 'A')

    def test_1437(self):
        solve = load_solution(1437)().kLengthApart
        self.assertTrue(solve([1, 0, 0, 1, 0, 0, 1], 2))
        self.assertFalse(solve([1, 0, 0, 1, 0, 1], 2))

    def test_1438(self):
        solve = load_solution(1438)().longestSubarray
        nums = [10, 1, 2, 4, 7, 2]
        for limit in range(10):
            valid = [nums[i:j] for i in range(len(nums)) for j in range(i+1, len(nums)+1)]
            self.assertEqual(solve(nums, limit), max(len(a) for a in valid if max(a)-min(a)<=limit))

    def test_1439(self):
        solve = load_solution(1439)().kthSmallest
        mat = [[1, 3, 11], [2, 4, 6]]
        expected = sorted(map(sum, product(*mat)))
        self.assertEqual([solve(mat, k) for k in range(1, 10)], expected)
