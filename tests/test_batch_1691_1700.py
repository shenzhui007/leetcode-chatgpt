import unittest

from tests.helpers import load_solution


class Batch1691To1700Tests(unittest.TestCase):
    def test_1691(self):
        solve = load_solution(1691)().maxHeight
        self.assertEqual(solve([[50, 45, 20], [95, 37, 53], [45, 23, 12]]), 190)
        self.assertEqual(solve([[7, 11, 17], [7, 17, 11]]), 34)

    def test_1694(self):
        solve = load_solution(1694)().reformatNumber
        self.assertEqual(solve('123 4-567'), '123-45-67')
        self.assertEqual(solve('12'), '12')

    def test_1695(self):
        solve = load_solution(1695)().maximumUniqueSubarray
        self.assertEqual(solve([4, 2, 4, 5, 6]), 17)
        self.assertEqual(solve([1, 1, 1]), 1)

    def test_1696(self):
        solve = load_solution(1696)().maxResult
        self.assertEqual(solve([1, -1, -2, 4, -7, 3], 2), 7)
        self.assertEqual(solve([-5, -1], 1), -6)

    def test_1697(self):
        solve = load_solution(1697)().distanceLimitedPathsExist
        self.assertEqual(solve(3, [[0, 1, 2], [1, 2, 4], [2, 0, 8], [1, 0, 16]],
                               [[0, 1, 2], [0, 2, 5]]), [False, True])

    def test_1700(self):
        solve = load_solution(1700)().countStudents
        self.assertEqual(solve([1, 1, 0, 0], [0, 1, 0, 1]), 0)
        self.assertEqual(solve([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]), 3)
