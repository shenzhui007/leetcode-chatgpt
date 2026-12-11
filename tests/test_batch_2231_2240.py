from itertools import product
import unittest
from tests.helpers import TreeNode, load_solution


class Batch2231To2240Tests(unittest.TestCase):
    def test_2231(self):
        solve = load_solution(2231)().largestInteger
        self.assertEqual(solve(1234), 3412)
        self.assertEqual(solve(65875), 87655)

    def test_2232(self):
        solve = load_solution(2232)().minimizeResult
        self.assertEqual(solve('247+38'), '2(47+38)')
        self.assertEqual(solve('12+34'), '1(2+3)4')
        self.assertEqual(solve('999+999'), '(999+999)')

    def test_2233(self):
        solve = load_solution(2233)().maximumProduct
        self.assertEqual(solve([0,4],5), 20)
        self.assertEqual(solve([6,3,3,2],2), 216)

    def test_2234(self):
        solve = load_solution(2234)().maximumBeauty
        self.assertEqual(solve([1,3,1,1],7,6,12,1), 14)
        self.assertEqual(solve([2,4,5,3],10,5,2,6), 30)
        for initial in product((1,2,3,4),repeat=3):
            best = 0
            for additions in product(range(5),repeat=3):
                if sum(additions) > 4:
                    continue
                values = [x+y for x,y in zip(initial,additions)]
                incomplete = [x for x in values if x < 4]
                beauty = (3-len(incomplete))*5 + min(incomplete,default=0)*2
                best = max(best,beauty)
            self.assertEqual(solve(initial,4,4,5,2), best)

    def test_2235(self):
        solve = load_solution(2235)().sum
        self.assertEqual(solve(12,5), 17)
        self.assertEqual(solve(-10,4), -6)

    def test_2236(self):
        solve = load_solution(2236)().checkTree
        self.assertTrue(solve(TreeNode(10,TreeNode(4),TreeNode(6))))
        self.assertFalse(solve(TreeNode(5,TreeNode(3),TreeNode(1))))

    def test_2239(self):
        solve = load_solution(2239)().findClosestNumber
        self.assertEqual(solve([-4,-2,1,4,8]), 1)
        self.assertEqual(solve([2,-1,1]), 1)

    def test_2240(self):
        solve = load_solution(2240)().waysToBuyPensPencils
        self.assertEqual(solve(20,10,5), 9)
        self.assertEqual(solve(5,10,10), 1)
        self.assertEqual(solve(20,5,10), 9)
