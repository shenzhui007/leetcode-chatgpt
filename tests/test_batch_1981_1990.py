import itertools
import unittest
from tests.helpers import load_solution


class Batch1981To1990Tests(unittest.TestCase):
    def test_1981(self):
        solve=load_solution(1981)().minimizeTheDifference
        self.assertEqual(solve([[1,2,3],[4,5,6],[7,8,9]],13),0)
        self.assertEqual(solve([[1],[2],[3]],100),94)
        self.assertEqual(solve([[5,6],[7]],2),10)
    def test_1982(self):
        solve=load_solution(1982)().recoverArray
        def subsets(nums):
            sums=[0]
            for x in nums:
                sums += [s+x for s in sums]
            return sorted(sums)
        for nums in itertools.product(range(-2,3),repeat=4):
            sums=subsets(nums)
            result=solve(len(nums),sums[::-1])
            self.assertEqual(subsets(result),sums)
    def test_1984(self):
        solve=load_solution(1984)().minimumDifference
        self.assertEqual(solve([9,4,1,7],2),2)
        self.assertEqual(solve([90],1),0)
    def test_1985(self):
        solve=load_solution(1985)().kthLargestNumber
        self.assertEqual(solve(['3','6','7','10'],4),'3')
        self.assertEqual(solve(['2','21','12','1'],3),'2')
        self.assertEqual(solve(['1','1','0'],2),'1')
    def test_1986(self):
        solve=load_solution(1986)().minSessions
        self.assertEqual(solve([1,2,3],3),2)
        self.assertEqual(solve([3,1,3,1,1],8),2)
        self.assertEqual(solve([1,2,3,4,5],15),1)
        self.assertEqual(solve([5,5,5,5],5),4)
    def test_1987(self):
        solve=load_solution(1987)().numberOfUniqueGoodSubsequences
        for chars in itertools.product('01',repeat=7):
            s=''.join(chars)
            subsequences={''.join(s[i] for i in range(len(s)) if mask>>i&1) for mask in range(1,1<<len(s))}
            expected=sum(t=='0' or t[0]=='1' for t in subsequences)
            self.assertEqual(solve(s),expected)
