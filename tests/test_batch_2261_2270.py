from itertools import product
import unittest
from tests.helpers import TreeNode, load_solution


class Batch2261To2270Tests(unittest.TestCase):
    def test_2261(self):
        solve = load_solution(2261)().countDistinct
        self.assertEqual(solve([2,3,3,2,2],2,2), 11)
        self.assertEqual(solve([1,2,3,4],4,1), 10)

    def test_2262(self):
        solve = load_solution(2262)().appealSum
        self.assertEqual(solve('abbca'), 28)
        self.assertEqual(solve('code'), 20)

    def test_2264(self):
        solve = load_solution(2264)().largestGoodInteger
        self.assertEqual(solve('6777133339'), '777')
        self.assertEqual(solve('2300019'), '000')
        self.assertEqual(solve('42352338'), '')

    def test_2265(self):
        solve = load_solution(2265)().averageOfSubtree
        root = TreeNode(4,TreeNode(8,TreeNode(0),TreeNode(1)),TreeNode(5,None,TreeNode(6)))
        self.assertEqual(solve(root), 5)
        self.assertEqual(solve(TreeNode(1)), 1)

    def test_2266(self):
        solve = load_solution(2266)().countTexts
        self.assertEqual(solve('22233'), 8)
        self.assertEqual(solve('7777'), 8)
        self.assertEqual(solve('222222222222222222222222222222222222'), 82876089)

    def test_2267(self):
        solve = load_solution(2267)().hasValidPath
        for chars in product('()',repeat=6):
            grid = [list(chars[:3]),list(chars[3:])]
            paths = [''.join(grid[0][:c+1]+grid[1][c:]) for c in range(3)]
            expected = any(path in ('(())','()()') for path in paths)
            self.assertEqual(solve(grid), expected)
        self.assertFalse(solve([list('()'),list('()')]))

    def test_2269(self):
        solve = load_solution(2269)().divisorSubstrings
        self.assertEqual(solve(240,2), 2)
        self.assertEqual(solve(430043,2), 2)

    def test_2270(self):
        solve = load_solution(2270)().waysToSplitArray
        self.assertEqual(solve([10,4,-8,7]), 2)
        self.assertEqual(solve([2,3,1,0]), 2)
