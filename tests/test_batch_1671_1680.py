import unittest
from itertools import combinations
from tests.helpers import load_solution


class Batch1671To1680Tests(unittest.TestCase):
    def test_1671(self):
        solve = load_solution(1671)().minimumMountainRemovals
        self.assertEqual(solve([2, 1, 1, 5, 6, 2, 3, 1]), 3)
        self.assertEqual(solve([1, 3, 1]), 0)

    def test_1672(self):
        self.assertEqual(load_solution(1672)().maximumWealth([[1, 5], [7, 3], [3, 5]]), 10)

    def test_1673(self):
        solve = load_solution(1673)().mostCompetitive
        values = [2, 4, 3, 3, 5, 4, 9, 6]
        for size in range(1, len(values) + 1):
            self.assertEqual(solve(values, size), list(min(combinations(values, size))))

    def test_1674(self):
        solve = load_solution(1674)().minMoves
        self.assertEqual(solve([1, 2, 4, 3], 4), 1)
        self.assertEqual(solve([1, 2, 2, 1], 2), 2)

    def test_1675(self):
        solve = load_solution(1675)().minimumDeviation
        self.assertEqual(solve([1, 2, 3, 4]), 1)
        self.assertEqual(solve([4, 1, 5, 20, 3]), 3)

    def test_1678(self):
        self.assertEqual(load_solution(1678)().interpret('G()(al)'), 'Goal')

    def test_1679(self):
        solve = load_solution(1679)().maxOperations
        self.assertEqual(solve([1, 2, 3, 4], 5), 2)
        self.assertEqual(solve([3, 1, 3, 4, 3], 6), 1)

    def test_1680(self):
        solve = load_solution(1680)().concatenatedBinary
        for number in range(1, 21):
            expected = int(''.join(bin(x)[2:] for x in range(1, number + 1)), 2) % (10**9 + 7)
            self.assertEqual(solve(number), expected)
