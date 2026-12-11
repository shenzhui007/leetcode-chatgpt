import unittest
from functools import reduce
from operator import and_
from tests.helpers import TreeNode, load_solution


class Batch1521To1530Tests(unittest.TestCase):
    def test_1521(self):
        solve = load_solution(1521)().closestToTarget
        values = [9, 12, 3, 7, 15]
        for target in range(20):
            expected = min(abs(reduce(and_, values[i:j]) - target)
                           for i in range(len(values)) for j in range(i + 1, len(values) + 1))
            self.assertEqual(solve(values, target), expected)

    def test_1523(self):
        solve = load_solution(1523)().countOdds
        self.assertEqual(solve(3, 7), 3)
        self.assertEqual(solve(0, 0), 0)

    def test_1524(self):
        solve = load_solution(1524)().numOfSubarrays
        self.assertEqual(solve([1, 3, 5]), 4)
        self.assertEqual(solve([2, 4, 6]), 0)

    def test_1525(self):
        solve = load_solution(1525)().numSplits
        self.assertEqual(solve('aacaba'), 2)
        self.assertEqual(solve('aaaaa'), 4)

    def test_1526(self):
        solve = load_solution(1526)().minNumberOperations
        self.assertEqual(solve([1, 2, 3, 2, 1]), 3)
        self.assertEqual(solve([3, 1, 1, 2]), 4)

    def test_1528(self):
        self.assertEqual(load_solution(1528)().restoreString('abc', [2, 0, 1]), 'bca')

    def test_1529(self):
        solve = load_solution(1529)().minFlips
        self.assertEqual(solve('10111'), 3)
        self.assertEqual(solve('000'), 0)

    def test_1530(self):
        solve = load_solution(1530)().countPairs
        root = TreeNode(0, TreeNode(0, TreeNode(0), TreeNode(0)), TreeNode(0))
        self.assertEqual([solve(root, d) for d in (1, 2, 3, 4)], [0, 1, 3, 3])
