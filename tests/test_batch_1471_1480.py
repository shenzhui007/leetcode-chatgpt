import unittest
from itertools import product
from tests.helpers import load_solution


class Batch1471To1480Tests(unittest.TestCase):
    def test_1471(self):
        solve = load_solution(1471)().getStrongest
        self.assertEqual(solve([1, 2, 3, 4, 5], 2), [5, 1])
        self.assertEqual(solve([6, 7, 11, 7, 6, 8], 5), [11, 8, 6, 6, 7])

    def test_1472(self):
        history = load_solution(1472, 'BrowserHistory')('a')
        history.visit('b')
        history.visit('c')
        self.assertEqual(history.back(1), 'b')
        history.visit('d')
        self.assertEqual(history.forward(10), 'd')
        self.assertEqual(history.back(10), 'a')
        self.assertEqual(history.forward(1), 'b')

    def test_1473(self):
        solve = load_solution(1473)().minCost
        costs = [[1, 10], [10, 1], [10, 1], [1, 10], [5, 1]]
        self.assertEqual(solve([0, 0, 0, 0, 0], costs, 5, 2, 3), 9)
        self.assertEqual(solve([0, 2, 1, 2, 0], costs, 5, 2, 3), 11)
        self.assertEqual(solve([1, 1, 2], [[1, 1]] * 3, 3, 2, 1), -1)

    def test_1475(self):
        self.assertEqual(load_solution(1475)().finalPrices([8, 4, 6, 2, 3]), [4, 2, 4, 2, 3])

    def test_1476(self):
        query = load_solution(1476, 'SubrectangleQueries')([[1, 2], [3, 4]])
        query.updateSubrectangle(0, 0, 1, 1, 5)
        query.updateSubrectangle(0, 1, 1, 1, 7)
        self.assertEqual((query.getValue(1, 0), query.getValue(1, 1)), (5, 7))

    def test_1477(self):
        solve = load_solution(1477)().minSumOfLengths
        for values in product((1, 2, 3), repeat=4):
            for target in (2, 3, 4):
                ranges = [(i, j) for i in range(4) for j in range(i + 1, 5)
                          if sum(values[i:j]) == target]
                best = min((j - i + b - a for i, j in ranges for a, b in ranges if j <= a),
                           default=-1)
                self.assertEqual(solve(list(values), target), best)

    def test_1478(self):
        solve = load_solution(1478)().minDistance
        self.assertEqual(solve([1, 4, 8, 10, 20], 3), 5)
        self.assertEqual(solve([2, 3, 5, 12, 18], 2), 9)
        self.assertEqual(solve([12, 2], 2), 0)

    def test_1480(self):
        self.assertEqual(load_solution(1480)().runningSum([1, -2, 3, 0]), [1, -1, 2, 2])
