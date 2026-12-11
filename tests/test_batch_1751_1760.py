import unittest
from tests.helpers import load_solution


class Batch1751To1760Tests(unittest.TestCase):
    def test_1751(self):
        solve=load_solution(1751)().maxValue
        self.assertEqual(solve([[1,2,4],[3,4,3],[2,3,1]],2),7)
        self.assertEqual(solve([[1,2,4],[3,4,3],[2,3,10]],2),10)
        self.assertEqual(solve([[1,1,5],[2,2,6],[3,3,4]],3),15)
    def test_1752(self):
        solve=load_solution(1752)().check
        self.assertTrue(solve([3,4,5,1,2]))
        self.assertFalse(solve([2,1,3,4]))
        self.assertTrue(solve([1,1,1]))
    def test_1753(self):
        solve=load_solution(1753)().maximumScore
        self.assertEqual(solve(2,4,6),6)
        self.assertEqual(solve(1,8,8),8)
        self.assertEqual(solve(1,1,100),2)
    def test_1754(self):
        solve=load_solution(1754)().largestMerge
        self.assertEqual(solve('cabaa','bcaaa'),'cbcabaaaaa')
        self.assertEqual(solve('abcabc','abdcaba'),'abdcabcabcaba')
    def test_1755(self):
        solve=load_solution(1755)().minAbsDifference
        self.assertEqual(solve([5,-7,3,5],6),0)
        self.assertEqual(solve([7,-9,15,-2],-5),1)
        self.assertEqual(solve([1,2,3],-7),7)
    def test_1758(self):
        solve=load_solution(1758)().minOperations
        self.assertEqual(solve('0100'),1)
        self.assertEqual(solve('10'),0)
        self.assertEqual(solve('1111'),2)
    def test_1759(self):
        solve=load_solution(1759)().countHomogenous
        self.assertEqual(solve('abbcccaa'),13)
        self.assertEqual(solve('xy'),2)
        self.assertEqual(solve('z'*100000),100000*100001//2%(10**9+7))
    def test_1760(self):
        solve=load_solution(1760)().minimumSize
        self.assertEqual(solve([9],2),3)
        self.assertEqual(solve([2,4,8,2],4),2)
        self.assertEqual(solve([7,17],2),7)
