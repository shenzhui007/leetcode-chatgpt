from itertools import product
import unittest
from tests.helpers import TreeNode, load_solution


class Batch2381To2390Tests(unittest.TestCase):
    def test_2381(self):
        solve = load_solution(2381)().shiftingLetters
        self.assertEqual(solve('abc',[[0,1,0],[1,2,1],[0,2,1]]), 'ace')
        self.assertEqual(solve('dztz',[[0,0,0],[1,1,1]]), 'catz')

    def test_2382(self):
        solve = load_solution(2382)().maximumSegmentSum
        self.assertEqual(solve([1,2,5,6,1],[0,3,2,4,1]), [14,7,2,2,0])
        self.assertEqual(solve([3,2,11,1],[3,2,1,0]), [16,5,3,0])

    def test_2383(self):
        solve = load_solution(2383)().minNumberOfHours
        self.assertEqual(solve(5,3,[1,4,3,2],[2,6,3,1]), 8)
        self.assertEqual(solve(2,4,[1],[3]), 0)

    def test_2384(self):
        solve = load_solution(2384)().largestPalindromic
        self.assertEqual(solve('444947137'), '7449447')
        self.assertEqual(solve('00009'), '9')
        self.assertEqual(solve('0000'), '0')
        self.assertEqual(solve('00001105'), '1005001')

    def test_2385(self):
        solve = load_solution(2385)().amountOfTime
        tree = TreeNode(1,TreeNode(5,None,TreeNode(4,TreeNode(9),TreeNode(2))),
                        TreeNode(3,TreeNode(10),TreeNode(6)))
        self.assertEqual(solve(tree,3), 4)
        self.assertEqual(solve(TreeNode(1),1), 0)

    def test_2386(self):
        solve = load_solution(2386)().kSum
        for values in product((-2,0,1),repeat=4):
            sums = sorted((sum(value for i,value in enumerate(values) if mask>>i&1)
                           for mask in range(1<<len(values))), reverse=True)
            for rank,expected in enumerate(sums,1):
                self.assertEqual(solve(values,rank), expected)

    def test_2389(self):
        solve = load_solution(2389)().answerQueries
        self.assertEqual(solve([4,5,2,1],[3,10,21]), [2,3,4])
        self.assertEqual(solve([2,3,4,5],[1]), [0])

    def test_2390(self):
        solve = load_solution(2390)().removeStars
        self.assertEqual(solve('leet**cod*e'), 'lecoe')
        self.assertEqual(solve('erase*****'), '')
