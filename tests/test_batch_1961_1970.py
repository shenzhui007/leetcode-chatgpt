import itertools
import unittest
from tests.helpers import load_solution


class Batch1961To1970Tests(unittest.TestCase):
    def test_1961(self):
        solve=load_solution(1961)().isPrefixString
        self.assertTrue(solve('iloveleetcode',['i','love','leetcode','apples']))
        self.assertFalse(solve('iloveleet',['i','love','leetcode']))
        self.assertFalse(solve('abc',['ab']))
    def test_1962(self):
        solve=load_solution(1962)().minStoneSum
        self.assertEqual(solve([5,4,9],2),12)
        self.assertEqual(solve([4,3,6,7],3),12)
        self.assertEqual(solve([1,1],100),2)
    def test_1963(self):
        solve=load_solution(1963)().minSwaps
        self.assertEqual(solve('][]['),1)
        self.assertEqual(solve(']]][[['),2)
        self.assertEqual(solve('[]'),0)
    def test_1964(self):
        solve=load_solution(1964)().longestObstacleCourseAtEachPosition
        self.assertEqual(solve([1,2,3,2]),[1,2,3,3])
        self.assertEqual(solve([3,1,5,6,4,2]),[1,1,2,3,2,2])
        for nums in itertools.product(range(3),repeat=5):
            dp=[]
            for i,x in enumerate(nums):
                dp.append(1+max((dp[j] for j in range(i) if nums[j]<=x),default=0))
            self.assertEqual(solve(nums),dp)
    def test_1967(self):
        solve=load_solution(1967)().numOfStrings
        self.assertEqual(solve(['a','abc','bc','d'],'abc'),3)
        self.assertEqual(solve(['a','a','a'],'ab'),3)
    def test_1968(self):
        solve=load_solution(1968)().rearrangeArray
        for n in range(3,8):
            sample=list(range(n,0,-1))
            result=solve(sample)
            self.assertEqual(sorted(result),sorted(sample))
            self.assertTrue(all(2*result[i]!=result[i-1]+result[i+1] for i in range(1,n-1)))
    def test_1969(self):
        solve=load_solution(1969)().minNonZeroProduct
        self.assertEqual(solve(1),1)
        self.assertEqual(solve(2),6)
        self.assertEqual(solve(3),1512)
        self.assertEqual(solve(60),813987236)
    def test_1970(self):
        solve=load_solution(1970)().latestDayToCross
        self.assertEqual(solve(2,2,[[1,1],[2,1],[1,2],[2,2]]),2)
        self.assertEqual(solve(2,2,[[1,1],[1,2],[2,1],[2,2]]),1)
        for cells in itertools.permutations([[1,1],[1,2],[2,1],[2,2]]):
            self.assertEqual(solve(2,2,cells),1 if cells[0][0]==cells[1][0] else 2 if cells[0][1]==cells[1][1] else 1)
