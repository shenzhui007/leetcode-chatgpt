import unittest
from tests.helpers import load_solution


class Batch1631To1640Tests(unittest.TestCase):
    def test_1631(self):
        solve = load_solution(1631)().minimumEffortPath
        self.assertEqual(solve([[1, 2, 2], [3, 8, 2], [5, 3, 5]]), 2)
        self.assertEqual(solve([[7]]), 0)

    def test_1632(self):
        solve = load_solution(1632)().matrixRankTransform
        self.assertEqual(solve([[1, 2], [3, 4]]), [[1, 2], [2, 3]])
        self.assertEqual(solve([[7, 7], [7, 7]]), [[1, 1], [1, 1]])
        self.assertEqual(solve([[20, -21, 14], [-19, 4, 19], [22, -47, 24], [-19, 4, 19]]),
                         [[4, 2, 3], [1, 3, 4], [5, 1, 6], [1, 3, 4]])

    def test_1636(self):
        self.assertEqual(load_solution(1636)().frequencySort([2, 3, 1, 3, 2]), [1, 3, 3, 2, 2])

    def test_1637(self):
        self.assertEqual(load_solution(1637)().maxWidthOfVerticalArea(
            [[8, 7], [9, 9], [7, 4], [9, 7]]), 1)

    def test_1638(self):
        solve = load_solution(1638)().countSubstrings
        self.assertEqual(solve('aba', 'baba'), 6)
        self.assertEqual(solve('ab', 'bb'), 3)

    def test_1639(self):
        solve = load_solution(1639)().numWays
        self.assertEqual(solve(['acca', 'bbbb', 'caca'], 'aba'), 6)
        self.assertEqual(solve(['ab', 'ba'], 'aba'), 0)

    def test_1640(self):
        solve = load_solution(1640)().canFormArray
        self.assertTrue(solve([91, 4, 64, 78], [[78], [4, 64], [91]]))
        self.assertFalse(solve([49, 18, 16], [[16, 18, 49]]))
