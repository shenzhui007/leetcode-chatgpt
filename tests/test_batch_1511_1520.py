import unittest
from math import sqrt

from tests.helpers import load_solution


class Batch1511To1520Tests(unittest.TestCase):
    def test_1512(self):
        self.assertEqual(load_solution(1512)().numIdenticalPairs([1, 2, 3, 1, 1, 3]), 4)

    def test_1513(self):
        solve = load_solution(1513)().numSub
        self.assertEqual(solve('0110111'), 9)
        self.assertEqual(solve('000'), 0)

    def test_1514(self):
        solve = load_solution(1514)().maxProbability
        edges = [[0, 1], [1, 2], [0, 2]]
        self.assertAlmostEqual(solve(3, edges, [0.5, 0.5, 0.2], 0, 2), 0.25)
        self.assertEqual(solve(3, [[0, 1]], [0.5], 0, 2), 0.0)

    def test_1515(self):
        solve = load_solution(1515)().getMinDistSum
        self.assertAlmostEqual(solve([[0, 1], [1, 0], [1, 2], [2, 1]]), 4, places=6)
        self.assertAlmostEqual(solve([[0, 0], [2, 2]]), 2 * sqrt(2), places=6)
        self.assertAlmostEqual(solve([[7, 21]]), 0, places=6)

    def test_1518(self):
        solve = load_solution(1518)().numWaterBottles
        self.assertEqual(solve(9, 3), 13)
        self.assertEqual(solve(1, 2), 1)

    def test_1519(self):
        solve = load_solution(1519)().countSubTrees
        self.assertEqual(solve(4, [[0, 1], [1, 2], [0, 3]], 'aaba'), [3, 1, 1, 1])
        size = 1300
        self.assertEqual(solve(size, [[i, i + 1] for i in range(size - 1)], 'a' * size),
                         list(range(size, 0, -1)))

    def test_1520(self):
        solve = load_solution(1520)().maxNumOfSubstrings
        self.assertCountEqual(solve('adefaddaccc'), ['e', 'f', 'ccc'])
        self.assertCountEqual(solve('abbaccd'), ['bb', 'cc', 'd'])
        self.assertEqual(solve('aaaa'), ['aaaa'])
