from itertools import product
import unittest
from tests.helpers import TreeNode, load_solution


class Batch2331To2340Tests(unittest.TestCase):
    def test_2331(self):
        solve = load_solution(2331)().evaluateTree
        self.assertTrue(solve(TreeNode(2,TreeNode(1),TreeNode(3,TreeNode(0),TreeNode(1)))))
        self.assertFalse(solve(TreeNode(3,TreeNode(0),TreeNode(1))))

    def test_2332(self):
        solve = load_solution(2332)().latestTimeCatchTheBus
        self.assertEqual(solve([10,20],[2,17,18,19],2), 16)
        self.assertEqual(solve([20,30,10],[19,13,26,4,25,11,21],2), 20)
        self.assertEqual(solve([3],[2],2), 3)

    def test_2333(self):
        solve = load_solution(2333)().minSumSquareDiff
        self.assertEqual(solve([1,2,3,4],[2,10,20,19],0,0), 579)
        self.assertEqual(solve([1,4,10,12],[5,8,6,9],1,1), 43)
        self.assertEqual(solve([1,2],[1,2],2,2), 0)

    def test_2334(self):
        solve = load_solution(2334)().validSubarraySize
        for values in product(range(1,4),repeat=4):
            for threshold in range(1,13):
                valid = {j-i for i in range(len(values)) for j in range(i+1,len(values)+1)
                         if min(values[i:j]) * (j-i) > threshold}
                self.assertIn(solve(values,threshold), valid or {-1})

    def test_2335(self):
        solve = load_solution(2335)().fillCups
        self.assertEqual(solve([1,4,2]), 4)
        self.assertEqual(solve([5,4,4]), 7)

    def test_2336(self):
        infinite = load_solution(2336,'SmallestInfiniteSet')()
        infinite.addBack(2)
        self.assertEqual(infinite.popSmallest(), 1)
        self.assertEqual(infinite.popSmallest(), 2)
        self.assertEqual(infinite.popSmallest(), 3)
        infinite.addBack(1)
        infinite.addBack(1)
        self.assertEqual(infinite.popSmallest(), 1)
        self.assertEqual(infinite.popSmallest(), 4)

    def test_2337(self):
        solve = load_solution(2337)().canChange
        self.assertTrue(solve('_L__R__R_','L______RR'))
        self.assertFalse(solve('R_L_','__LR'))
        self.assertFalse(solve('_R','R_'))
        self.assertTrue(solve('___','___'))

    def test_2338(self):
        solve = load_solution(2338)().idealArrays
        self.assertEqual(solve(2,5), 10)
        self.assertEqual(solve(5,3), 11)
        for length,maximum in [(1,6),(3,5),(4,6)]:
            expected = sum(all(b%a==0 for a,b in zip(values,values[1:]))
                           for values in product(range(1,maximum+1), repeat=length))
            self.assertEqual(solve(length,maximum), expected)
