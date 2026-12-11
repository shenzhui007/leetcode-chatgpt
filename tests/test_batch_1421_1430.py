import unittest
from itertools import product

from tests.helpers import load_solution


class Batch1421To1430Tests(unittest.TestCase):
    def test_1422(self):
        solve = load_solution(1422)().maxScore
        self.assertEqual(solve('011101'), 5)
        self.assertEqual(solve('00'), 1)
        self.assertEqual(solve('11'), 1)

    def test_1423(self):
        solve = load_solution(1423)().maxScore
        cards = [1, 2, 3, 4, 5, 6, 1]
        for k in range(1, len(cards) + 1):
            expected = max(sum(cards[:i]) + sum(cards[len(cards) - (k - i):])
                           for i in range(k + 1))
            self.assertEqual(solve(cards, k), expected)

    def test_1424(self):
        solve = load_solution(1424)().findDiagonalOrder
        self.assertEqual(solve([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 4, 2, 7, 5, 3, 8, 6, 9])
        self.assertEqual(solve([[1, 2, 3, 4], [5], [6, 7]]), [1, 5, 2, 6, 3, 7, 4])

    def test_1425(self):
        solve = load_solution(1425)().constrainedSubsetSum
        for nums in product((-3, 0, 4), repeat=4):
            for k in range(1, len(nums)):
                dp = []
                for i, value in enumerate(nums):
                    dp.append(value + max([0] + dp[max(0, i - k):i]))
                self.assertEqual(solve(list(nums), k), max(dp))
