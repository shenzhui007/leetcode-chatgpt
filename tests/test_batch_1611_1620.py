import unittest
from tests.helpers import load_solution


class Batch1611To1620Tests(unittest.TestCase):
    def test_1611(self):
        solve = load_solution(1611)().minimumOneBitOperations
        for number in range(100):
            self.assertEqual(solve(number ^ (number >> 1)), number)

    def test_1614(self):
        self.assertEqual(load_solution(1614)().maxDepth('(1+(2*3)+((8)/4))+1'), 3)

    def test_1615(self):
        solve = load_solution(1615)().maximalNetworkRank
        self.assertEqual(solve(4, [[0, 1], [0, 3], [1, 2], [1, 3]]), 4)
        self.assertEqual(solve(2, []), 0)

    def test_1616(self):
        solve = load_solution(1616)().checkPalindromeFormation
        self.assertTrue(solve('ulacfd', 'jizalu'))
        self.assertFalse(solve('abc', 'def'))

    def test_1617(self):
        solve = load_solution(1617)().countSubgraphsForEachDiameter
        self.assertEqual(solve(4, [[1, 2], [2, 3], [2, 4]]), [3, 4, 0])
        self.assertEqual(solve(4, [[1, 2], [2, 3], [3, 4]]), [3, 2, 1])

    def test_1619(self):
        self.assertEqual(load_solution(1619)().trimMean([1000] + [10] * 18 + [0]), 10)

    def test_1620(self):
        solve = load_solution(1620)().bestCoordinate
        self.assertEqual(solve([[1, 2, 5], [2, 1, 7], [3, 1, 9]], 2), [2, 1])
        self.assertEqual(solve([[4, 4, 0]], 2), [0, 0])
