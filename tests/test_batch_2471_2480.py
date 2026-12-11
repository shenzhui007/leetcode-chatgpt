from functools import lru_cache
from itertools import combinations, product
import unittest

from tests.helpers import TreeNode, load_solution


class Batch2471To2480Tests(unittest.TestCase):
    def test_2471(self):
        solve = load_solution(2471)().minimumOperations
        root = TreeNode(1, TreeNode(4, TreeNode(7), TreeNode(6)), TreeNode(3, TreeNode(8), TreeNode(5)))
        self.assertEqual(solve(root), 3)
        self.assertEqual(solve(TreeNode(1)), 0)

    def test_2472(self):
        solve = load_solution(2472)().maxPalindromes

        @lru_cache(None)
        def brute(s, k):
            if len(s) < k:
                return 0
            candidates = [brute(s[1:], k)]
            for end in range(k, len(s) + 1):
                if s[:end] == s[:end][::-1]:
                    candidates.append(1 + brute(s[end:], k))
            return max(candidates)

        for chars in product('ab', repeat=8):
            s = ''.join(chars)
            for k in range(1, 9):
                self.assertEqual(solve(s, k), brute(s, k))

    def test_2475(self):
        solve = load_solution(2475)().unequalTriplets
        self.assertEqual(solve([4, 4, 2, 4, 3]), 3)
        self.assertEqual(solve([1, 1, 1, 1]), 0)
        self.assertEqual(solve([1, 2, 3, 4]), 4)

    def test_2476(self):
        solve = load_solution(2476)().closestNodes
        root = TreeNode(4, TreeNode(2), TreeNode(7, TreeNode(5)))
        self.assertEqual(solve(root, [1, 2, 3, 5, 6, 8]), [[-1, 2], [2, 2], [2, 4], [5, 5], [5, 7], [7, -1]])

    def test_2477(self):
        solve = load_solution(2477)().minimumFuelCost
        self.assertEqual(solve([], 1), 0)
        self.assertEqual(solve([[0, 1], [0, 2], [0, 3]], 5), 3)
        self.assertEqual(solve([[0, 1], [1, 2], [2, 3]], 2), 4)

    def test_2478(self):
        solve = load_solution(2478)().beautifulPartitions
        self.assertEqual(solve('23542185131', 3, 2), 3)
        for chars in product('21', repeat=7):
            s = ''.join(chars)
            for k in (1, 2, 3):
                for minimum in (1, 2, 3):
                    expected = 0
                    for cuts in combinations(range(1, len(s)), k - 1):
                        bounds = (0,) + cuts + (len(s),)
                        expected += all(b - a >= minimum and s[a] == '2' and s[b - 1] == '1'
                                        for a, b in zip(bounds, bounds[1:]))
                    self.assertEqual(solve(s, k, minimum), expected)
