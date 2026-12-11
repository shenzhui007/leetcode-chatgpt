import unittest
from functools import reduce
from operator import xor
from tests.helpers import load_solution


class Batch1481To1490Tests(unittest.TestCase):
    def test_1481(self):
        solve = load_solution(1481)().findLeastNumOfUniqueInts
        self.assertEqual(solve([4, 3, 1, 1, 3, 3, 2], 3), 2)
        self.assertEqual(solve([7, 7], 2), 0)

    def test_1482(self):
        solve = load_solution(1482)().minDays
        self.assertEqual(solve([1, 10, 3, 10, 2], 3, 1), 3)
        self.assertEqual(solve([1, 10, 3, 10, 2], 3, 2), -1)
        self.assertEqual(solve([7, 7, 7, 7, 12, 7, 7], 2, 3), 12)

    def test_1483(self):
        tree = load_solution(1483, 'TreeAncestor')(7, [-1, 0, 0, 1, 1, 2, 2])
        self.assertEqual([tree.getKthAncestor(5, k) for k in (1, 2, 3, 100)], [2, 0, -1, -1])

    def test_1486(self):
        solve = load_solution(1486)().xorOperation
        for n in range(1, 11):
            for start in range(20):
                self.assertEqual(solve(n, start), reduce(xor, range(start, start + 2 * n, 2)))

    def test_1487(self):
        solve = load_solution(1487)().getFolderNames
        self.assertEqual(solve(['gta', 'gta(1)', 'gta', 'gta(1)', 'gta']),
                         ['gta', 'gta(1)', 'gta(2)', 'gta(1)(1)', 'gta(3)'])

    def test_1488(self):
        solve = load_solution(1488)().avoidFlood
        self.assertEqual(solve([1, 2, 0, 1, 2]), [])
        rains = [1, 2, 0, 0, 2, 1]
        days = solve(rains)
        self.assertEqual(len(days), len(rains))
        full = set()
        for lake, command in zip(rains, days):
            if lake:
                self.assertEqual(command, -1)
                self.assertNotIn(lake, full)
                full.add(lake)
            else:
                full.discard(command)

    def test_1489(self):
        solve = load_solution(1489)().findCriticalAndPseudoCriticalEdges
        edges = [[0, 1, 1], [1, 2, 1], [2, 3, 2], [0, 3, 2],
                 [0, 4, 3], [3, 4, 3], [1, 4, 6]]
        self.assertEqual(solve(5, edges), [[0, 1], [2, 3, 4, 5]])
        self.assertEqual(solve(2, [[0, 1, 1]]), [[0], []])
