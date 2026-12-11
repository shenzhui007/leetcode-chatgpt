import unittest
from itertools import permutations
from tests.helpers import load_solution


class Batch1581To1590Tests(unittest.TestCase):
    def test_1582(self):
        self.assertEqual(load_solution(1582)().numSpecial([[1, 0, 0], [0, 0, 1], [1, 0, 0]]), 1)

    def test_1583(self):
        solve = load_solution(1583)().unhappyFriends
        preferences = [[1, 2, 3], [3, 2, 0], [3, 1, 0], [1, 2, 0]]
        self.assertEqual(solve(4, preferences, [[0, 1], [2, 3]]), 2)

    def test_1584(self):
        solve = load_solution(1584)().minCostConnectPoints
        self.assertEqual(solve([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]), 20)
        self.assertEqual(solve([[0, 0]]), 0)

    def test_1585(self):
        solve = load_solution(1585)().isTransformable
        self.assertTrue(solve('84532', '34852'))
        self.assertFalse(solve('12345', '12435'))
        self.assertFalse(solve('1', '2'))

    def test_1588(self):
        solve = load_solution(1588)().sumOddLengthSubarrays
        self.assertEqual(solve([1, 4, 2, 5, 3]), 58)
        self.assertEqual(solve([1, 2]), 3)

    def test_1589(self):
        solve = load_solution(1589)().maxSumRangeQuery
        requests = [[1, 3], [0, 1], [2, 3]]
        values = [1, 2, 3, 4]
        expected = max(sum(sum(order[i:j + 1]) for i, j in requests)
                       for order in permutations(values))
        self.assertEqual(solve(values, requests), expected)

    def test_1590(self):
        solve = load_solution(1590)().minSubarray
        self.assertEqual(solve([3, 1, 4, 2], 6), 1)
        self.assertEqual(solve([6, 3, 5, 2], 9), 2)
        self.assertEqual(solve([1, 2, 3], 7), -1)
