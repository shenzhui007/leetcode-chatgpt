import unittest
from itertools import product

from tests.helpers import TreeNode, load_solution


class Batch1441To1450Tests(unittest.TestCase):
    def test_1441(self):
        self.assertEqual(load_solution(1441)().buildArray([1, 3], 9),
                         ['Push', 'Push', 'Pop', 'Push'])

    def test_1442(self):
        solve = load_solution(1442)().countTriplets
        for values in product(range(3), repeat=4):
            expected = 0
            for first in range(4):
                prefix = values[first]
                for last in range(first + 1, 4):
                    prefix ^= values[last]
                    if prefix == 0:
                        expected += last - first
            self.assertEqual(solve(list(values)), expected)

    def test_1443(self):
        solve = load_solution(1443)().minTime
        n = 2500
        self.assertEqual(solve(n, [[i, i + 1] for i in range(n - 1)],
                               [False] * (n - 1) + [True]), 2 * (n - 1))
        self.assertEqual(solve(1, [], [True]), 0)

    def test_1444(self):
        solve = load_solution(1444)().ways
        self.assertEqual(solve(['A..', 'AAA', '...'], 3), 3)
        self.assertEqual(solve(['...', '...'], 1), 0)
        self.assertEqual(solve(['AA', 'AA'], 3), 2)

    def test_1446(self):
        solve = load_solution(1446)().maxPower
        self.assertEqual(solve('abbcccdddde'), 4)
        self.assertEqual(solve('z'), 1)

    def test_1447(self):
        solve = load_solution(1447)().simplifiedFractions
        self.assertCountEqual(solve(4), ['1/2', '1/3', '2/3', '1/4', '3/4'])
        self.assertEqual(solve(1), [])

    def test_1448(self):
        root = TreeNode(3, TreeNode(1, TreeNode(3)), TreeNode(4, TreeNode(1), TreeNode(5)))
        self.assertEqual(load_solution(1448)().goodNodes(root), 4)

    def test_1449(self):
        solve = load_solution(1449)().largestNumber
        self.assertEqual(solve([4, 3, 2, 5, 6, 7, 2, 5, 5], 9), '7772')
        self.assertEqual(solve([2] * 9, 3), '0')
        self.assertEqual(solve([1] * 9, 3), '999')

    def test_1450(self):
        solve = load_solution(1450)().busyStudent
        self.assertEqual(solve([1, 2, 3], [3, 2, 7], 3), 2)
