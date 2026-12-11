import unittest
from itertools import product

from tests.helpers import load_solution


class Batch1411To1420Tests(unittest.TestCase):
    def test_1411(self):
        solve = load_solution(1411)().numOfWays
        self.assertEqual([solve(n) for n in (1, 2, 3)], [12, 54, 246])

    def test_1413(self):
        solve = load_solution(1413)().minStartValue
        self.assertEqual(solve([-3, 2, -3, 4, 2]), 5)
        self.assertEqual(solve([1, 2]), 1)

    def test_1414(self):
        solve = load_solution(1414)().findMinFibonacciNumbers
        self.assertEqual([solve(k) for k in (1, 7, 10, 19)], [1, 2, 2, 3])

    def test_1415(self):
        solve = load_solution(1415)().getHappyString
        for n in range(1, 5):
            expected = [''.join(p) for p in product('abc', repeat=n)
                        if all(a != b for a, b in zip(p, p[1:]))]
            self.assertEqual([solve(n, k) for k in range(1, len(expected) + 1)], expected)
            self.assertEqual(solve(n, len(expected) + 1), '')

    def test_1416(self):
        solve = load_solution(1416)().numberOfArrays
        self.assertEqual(solve('1000', 10000), 1)
        self.assertEqual(solve('1000', 10), 0)
        self.assertEqual(solve('1317', 2000), 8)

    def test_1417(self):
        solve = load_solution(1417)().reformat
        answer = solve('a0b1c2')
        self.assertCountEqual(answer, 'a0b1c2')
        self.assertTrue(all(a.isdigit() != b.isdigit() for a, b in zip(answer, answer[1:])))
        self.assertEqual(solve('leetcode'), '')

    def test_1418(self):
        solve = load_solution(1418)().displayTable
        orders = [['A', '10', 'Tea'], ['B', '2', 'Pie'], ['C', '2', 'Pie']]
        self.assertEqual(solve(orders), [['Table', 'Pie', 'Tea'], ['2', '2', '0'], ['10', '0', '1']])

    def test_1419(self):
        solve = load_solution(1419)().minNumberOfFrogs
        self.assertEqual(solve('croakcroak'), 1)
        self.assertEqual(solve('crcoakroak'), 2)
        self.assertEqual(solve('croakcroa'), -1)
        self.assertEqual(solve('crook'), -1)

    def test_1420(self):
        solve = load_solution(1420)().numOfArrays
        for n in range(1, 5):
            for m in range(1, 5):
                expected = [0] * (n + 1)
                for values in product(range(1, m + 1), repeat=n):
                    maximum = cost = 0
                    for value in values:
                        if value > maximum:
                            maximum = value
                            cost += 1
                    expected[cost] += 1
                self.assertEqual([solve(n, m, k) for k in range(n + 1)], expected)
