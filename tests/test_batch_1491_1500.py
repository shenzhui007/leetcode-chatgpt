import unittest
from itertools import combinations
from tests.helpers import load_solution


class Batch1491To1500Tests(unittest.TestCase):
    def test_1491(self):
        self.assertEqual(load_solution(1491)().average([4000, 3000, 1000, 2000]), 2500)

    def test_1492(self):
        solve = load_solution(1492)().kthFactor
        self.assertEqual([solve(36, k) for k in range(1, 11)], [1, 2, 3, 4, 6, 9, 12, 18, 36, -1])

    def test_1493(self):
        solve = load_solution(1493)().longestSubarray
        self.assertEqual([solve(a) for a in ([1, 1], [0, 0], [1, 1, 0, 1])], [1, 0, 3])

    def test_1494(self):
        solve = load_solution(1494)().minNumberOfSemesters
        self.assertEqual(solve(4, [[2, 1], [3, 1], [1, 4]], 2), 3)
        self.assertEqual(solve(5, [[2, 1], [3, 1], [4, 1], [1, 5]], 2), 4)
        self.assertEqual(solve(11, [], 2), 6)

    def test_1496(self):
        solve = load_solution(1496)().isPathCrossing
        self.assertFalse(solve('NES'))
        self.assertTrue(solve('NESW'))

    def test_1497(self):
        solve = load_solution(1497)().canArrange
        self.assertTrue(solve([-1, 1, -2, 2], 3))
        self.assertFalse(solve([2, 2, 0, 2], 4))

    def test_1498(self):
        solve = load_solution(1498)().numSubseq
        for nums in ([3, 5, 6, 7], [3, 3, 6, 8], [1, 1, 1]):
            for target in range(2, 15):
                expected = sum(min(subset) + max(subset) <= target
                               for size in range(1, len(nums) + 1)
                               for subset in combinations(nums, size))
                self.assertEqual(solve(nums, target), expected)

    def test_1499(self):
        solve = load_solution(1499)().findMaxValueOfEquation
        points = [[1, 3], [2, 0], [5, 10], [6, -10], [7, -2]]
        for k in range(1, 8):
            expected = max(a[1] + b[1] + b[0] - a[0] for a, b in combinations(points, 2)
                           if b[0] - a[0] <= k)
            self.assertEqual(solve(points, k), expected)
