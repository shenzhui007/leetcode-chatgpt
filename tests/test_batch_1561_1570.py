import unittest
from functools import cache
from itertools import permutations, product
from tests.helpers import load_solution


class Batch1561To1570Tests(unittest.TestCase):
    def test_1561(self):
        self.assertEqual(load_solution(1561)().maxCoins([2, 4, 1, 2, 7, 8]), 9)

    def test_1562(self):
        solve = load_solution(1562)().findLatestStep
        self.assertEqual(solve([3, 5, 1, 2, 4], 1), 4)
        self.assertEqual(solve([3, 1, 5, 4, 2], 2), -1)

    def test_1563(self):
        solve = load_solution(1563)().stoneGameV

        @cache
        def reference(values):
            best = 0
            for i in range(1, len(values)):
                left, right = values[:i], values[i:]
                a, b = sum(left), sum(right)
                if a <= b:
                    best = max(best, a + reference(left))
                if b <= a:
                    best = max(best, b + reference(right))
            return best

        for values in product((1, 2, 3), repeat=5):
            self.assertEqual(solve(list(values)), reference(values))

    def test_1566(self):
        solve = load_solution(1566)().containsPattern
        self.assertTrue(solve([1, 2, 1, 2, 1, 2], 2, 3))
        self.assertFalse(solve([1, 2, 1, 2, 1], 2, 3))

    def test_1567(self):
        solve = load_solution(1567)().getMaxLen
        self.assertEqual([solve(a) for a in ([1, -2, -3, 4], [0, 1, -2, -3, -4], [-1])],
                         [4, 3, 0])

    def test_1568(self):
        solve = load_solution(1568)().minDays
        self.assertEqual(solve([[1, 1], [1, 1]]), 2)
        self.assertEqual(solve([[1, 1, 1]]), 1)
        self.assertEqual(solve([[1, 0, 1]]), 0)

    def test_1569(self):
        solve = load_solution(1569)().numOfWays

        def shape(values):
            if not values:
                return None
            root, *rest = values
            return root, shape([v for v in rest if v < root]), shape([v for v in rest if v > root])

        candidates = list(permutations(range(1, 6)))
        for values in candidates[::7]:
            expected = sum(shape(other) == shape(values) for other in candidates) - 1
            self.assertEqual(solve(list(values)), expected)
        self.assertEqual(solve(list(range(1, 1001))), 0)
