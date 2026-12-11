import unittest
from heapq import heapify, heappop, heappush
from itertools import product
from tests.helpers import load_solution


class Batch1641To1650Tests(unittest.TestCase):
    def test_1641(self):
        self.assertEqual(load_solution(1641)().countVowelStrings(2), 15)

    def test_1642(self):
        solve = load_solution(1642)().furthestBuilding
        self.assertEqual(solve([4, 2, 7, 6, 9, 14, 12], 5, 1), 4)
        self.assertEqual(solve([1, 7], 0, 1), 1)

    def test_1643(self):
        solve = load_solution(1643)().kthSmallestPath
        self.assertEqual([solve([1, 2], k) for k in (1, 2, 3)], ['HHV', 'HVH', 'VHH'])

    def test_1646(self):
        solve = load_solution(1646)().getMaximumGenerated
        self.assertEqual([solve(n) for n in (0, 1, 2, 7)], [0, 1, 1, 3])

    def test_1647(self):
        solve = load_solution(1647)().minDeletions
        self.assertEqual([solve(s) for s in ('aab', 'aaabbbcc', 'ceabaacb')], [0, 2, 2])

    def test_1648(self):
        solve = load_solution(1648)().maxProfit
        for inventory in product((1, 2, 3), repeat=3):
            heap = [-n for n in inventory]
            heapify(heap)
            expected = 0
            for orders in range(1, sum(inventory) + 1):
                top = heappop(heap)
                expected -= top
                heappush(heap, top + 1)
                self.assertEqual(solve(inventory, orders), expected)

    def test_1649(self):
        solve = load_solution(1649)().createSortedArray
        self.assertEqual(solve([1, 5, 6, 2]), 1)
        self.assertEqual(solve([1, 3, 3, 3, 2, 4, 2, 1, 2]), 4)
