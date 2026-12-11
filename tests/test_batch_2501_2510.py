from itertools import combinations
import unittest

from tests.helpers import load_solution


class Batch2501To2510Tests(unittest.TestCase):
    def test_2501(self):
        solve = load_solution(2501)().longestSquareStreak
        self.assertEqual(solve([4, 3, 6, 16, 8, 2]), 3)
        self.assertEqual(solve([2, 3, 5, 6, 7]), -1)
        self.assertEqual(solve([2, 4, 16, 256, 65536, 2]), 5)

    def test_2502(self):
        allocator = load_solution(2502, 'Allocator')(6)
        self.assertEqual(allocator.allocate(2, 1), 0)
        self.assertEqual(allocator.allocate(3, 2), 2)
        self.assertEqual(allocator.allocate(1, 1), 5)
        self.assertEqual(allocator.allocate(1, 3), -1)
        self.assertEqual(allocator.freeMemory(1), 3)
        self.assertEqual(allocator.allocate(3, 3), -1)
        self.assertEqual(allocator.freeMemory(2), 3)
        self.assertEqual(allocator.allocate(6, 3), 0)
        self.assertEqual(allocator.freeMemory(42), 0)

    def test_2503(self):
        solve = load_solution(2503)().maxPoints
        self.assertEqual(solve([[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]), [5, 8, 1])
        self.assertEqual(solve([[4, 1], [3, 2]], [5, 4, 1, 8, 5]), [4, 0, 0, 4, 4])

    def test_2506(self):
        solve = load_solution(2506)().similarPairs
        self.assertEqual(solve(['aba', 'aabb', 'abcd', 'bac', 'aabc']), 2)
        self.assertEqual(solve(['abc', 'cba', 'abbc']), 3)

    def test_2507(self):
        solve = load_solution(2507)().smallestValue
        self.assertEqual(solve(15), 5)
        self.assertEqual(solve(4), 4)
        self.assertEqual(solve(17), 17)
        self.assertEqual(solve(100), 5)

    def test_2508(self):
        solve = load_solution(2508)().isPossible
        all_edges = list(combinations(range(1, 5), 2))
        for mask in range(1 << len(all_edges)):
            edges = [edge for i, edge in enumerate(all_edges) if mask >> i & 1]
            free = [edge for edge in all_edges if edge not in edges]
            expected = any(
                all(sum(node in edge for edge in edges + list(extra)) % 2 == 0 for node in range(1, 5))
                for count in range(3) for extra in combinations(free, count)
            )
            self.assertEqual(solve(4, edges), expected)

    def test_2509(self):
        solve = load_solution(2509)().cycleLengthQueries
        self.assertEqual(solve(3, [[5, 3], [4, 7], [2, 3]]), [4, 5, 3])
        self.assertEqual(solve(30, [[1, 1 << 29]]), [30])
