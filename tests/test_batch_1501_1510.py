import unittest
from itertools import product
from tests.helpers import load_solution


class Batch1501To1510Tests(unittest.TestCase):
    def test_1502(self):
        solve = load_solution(1502)().canMakeArithmeticProgression
        self.assertTrue(solve([3, 5, 1]))
        self.assertFalse(solve([1, 2, 4]))

    def test_1503(self):
        solve = load_solution(1503)().getLastMoment
        self.assertEqual(solve(4, [4, 3], [0, 1]), 4)
        self.assertEqual(solve(7, [], [0, 1, 2]), 7)

    def test_1504(self):
        solve = load_solution(1504)().numSubmat
        for bits in product((0, 1), repeat=6):
            mat = [bits[:3], bits[3:]]
            expected = sum(all(mat[i][j] for i in range(r1, r2 + 1) for j in range(c1, c2 + 1))
                           for r1 in range(2) for r2 in range(r1, 2)
                           for c1 in range(3) for c2 in range(c1, 3))
            self.assertEqual(solve(mat), expected)

    def test_1505(self):
        solve = load_solution(1505)().minInteger
        self.assertEqual(solve('4321', 4), '1342')
        self.assertEqual(solve('100', 1), '010')
        states = {'2013'}
        for k in range(7):
            self.assertEqual(solve('2013', k), min(states))
            states |= {s[:i] + s[i + 1] + s[i] + s[i + 2:]
                       for s in states for i in range(len(s) - 1)}

    def test_1507(self):
        self.assertEqual(load_solution(1507)().reformatDate('6th Jun 1933'), '1933-06-06')

    def test_1508(self):
        solve = load_solution(1508)().rangeSum
        self.assertEqual(solve([1, 2, 3, 4], 4, 1, 5), 13)
        self.assertEqual(solve([1, 2, 3, 4], 4, 3, 4), 6)

    def test_1509(self):
        solve = load_solution(1509)().minDifference
        self.assertEqual(solve([1, 5, 0, 10, 14]), 1)
        self.assertEqual(solve([5, 3, 2, 4]), 0)

    def test_1510(self):
        solve = load_solution(1510)().winnerSquareGame
        self.assertEqual([solve(n) for n in (1, 2, 4, 7, 17)], [True, False, True, False, False])
