import itertools
import unittest
from tests.helpers import load_solution


class Batch2001To2010Tests(unittest.TestCase):
    def test_2001(self):
        solve=load_solution(2001)().interchangeableRectangles
        self.assertEqual(solve([[4,8],[3,6],[10,20],[15,30]]),6)
        self.assertEqual(solve([[4,5],[7,8]]),0)
    def test_2002(self):
        solve=load_solution(2002)().maxProduct
        self.assertEqual(solve('leetcodecom'),9)
        self.assertEqual(solve('bb'),1)
        self.assertEqual(solve('accbcaxxcxx'),25)
        self.assertEqual(solve('a'*12),36)
    def test_2003(self):
        solve=load_solution(2003)().smallestMissingValueSubtree
        self.assertEqual(solve([-1,0,0,2],[1,2,3,4]),[5,1,1,1])
        self.assertEqual(solve([-1,0,1,0,3,3],[5,4,6,2,1,3]),[7,1,1,4,2,1])
        self.assertEqual(solve([-1,0,1],[2,3,4]),[1,1,1])
    def test_2006(self):
        solve=load_solution(2006)().countKDifference
        self.assertEqual(solve([1,2,2,1],1),4)
        self.assertEqual(solve([1,3],3),0)
    def test_2007(self):
        solve=load_solution(2007)().findOriginalArray
        self.assertEqual(solve([1,3,4,2,6,8]),[1,3,4])
        self.assertEqual(solve([6,3,0,1]),[])
        self.assertEqual(solve([0,0,0,0]),[0,0])
        for nums in itertools.product(range(5),repeat=4):
            changed=sorted(nums+tuple(2*x for x in nums))
            self.assertEqual(solve(changed),sorted(nums))
    def test_2008(self):
        solve=load_solution(2008)().maxTaxiEarnings
        self.assertEqual(solve(5,[[2,5,4],[1,5,1]]),7)
        self.assertEqual(solve(5,[[1,3,1],[3,5,3],[1,5,1]]),8)
    def test_2009(self):
        solve=load_solution(2009)().minOperations
        self.assertEqual(solve([4,2,5,3]),0)
        self.assertEqual(solve([1,2,3,5,6]),1)
        self.assertEqual(solve([1,10,100,1000]),3)
        self.assertEqual(solve([1,1,1,1]),3)
