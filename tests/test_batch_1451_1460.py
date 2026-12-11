import unittest
from itertools import combinations

from tests.helpers import TreeNode, load_solution


class Batch1451To1460Tests(unittest.TestCase):
    def test_1451(self):
        solve = load_solution(1451)().arrangeWords
        self.assertEqual(solve('Leetcode is cool'), 'Is cool leetcode')
        self.assertEqual(solve('Keep calm'), 'Keep calm')

    def test_1452(self):
        solve = load_solution(1452)().peopleIndexes
        self.assertEqual(solve([['a', 'b'], ['a'], ['c'], ['b', 'c']]), [0, 3])

    def test_1453(self):
        solve = load_solution(1453)().numPoints
        self.assertEqual(solve([[-2, 0], [2, 0], [0, 2], [0, -2]], 2), 4)
        self.assertEqual(solve([[0, 0], [3, 0], [0, 3]], 1), 1)
        self.assertEqual(solve([[0, 0], [2, 0], [1, 1]], 1), 3)

    def test_1455(self):
        solve = load_solution(1455)().isPrefixOfWord
        self.assertEqual(solve('i love eating burger', 'burg'), 4)
        self.assertEqual(solve('hello world', 'or'), -1)

    def test_1456(self):
        solve = load_solution(1456)().maxVowels
        self.assertEqual(solve('abciiidef', 3), 3)
        self.assertEqual(solve('rhythm', 6), 0)

    def test_1457(self):
        root = TreeNode(2, TreeNode(3, TreeNode(3), TreeNode(1)), TreeNode(1, None, TreeNode(1)))
        self.assertEqual(load_solution(1457)().pseudoPalindromicPaths(root), 2)

    def test_1458(self):
        solve = load_solution(1458)().maxDotProduct
        for a, b in [([-1, -1], [1, 1]), ([2, 1, -2, 5], [3, 0, -6]), ([0], [1])]:
            expected = max(sum(x * y for x, y in zip(first, second))
                           for k in range(1, min(len(a), len(b)) + 1)
                           for first in combinations(a, k) for second in combinations(b, k))
            self.assertEqual(solve(a, b), expected)

    def test_1460(self):
        solve = load_solution(1460)().canBeEqual
        self.assertTrue(solve([1, 2, 2], [2, 1, 2]))
        self.assertFalse(solve([1, 2, 2], [1, 1, 2]))
