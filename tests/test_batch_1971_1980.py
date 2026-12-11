import itertools
import unittest
from tests.helpers import load_solution


class Batch1971To1980Tests(unittest.TestCase):
    def test_1971(self):
        solve=load_solution(1971)().validPath
        self.assertTrue(solve(3,[[0,1],[1,2],[2,0]],0,2))
        self.assertFalse(solve(6,[[0,1],[0,2],[3,5],[5,4],[4,3]],0,5))
        self.assertTrue(solve(1,[],0,0))
    def test_1974(self):
        solve=load_solution(1974)().minTimeToType
        self.assertEqual(solve('abc'),5)
        self.assertEqual(solve('bza'),7)
        self.assertEqual(solve('zjpc'),34)
    def test_1975(self):
        solve=load_solution(1975)().maxMatrixSum
        self.assertEqual(solve([[1,-1],[-1,1]]),4)
        self.assertEqual(solve([[1,2,3],[-1,-2,-3],[1,2,3]]),16)
        self.assertEqual(solve([[0,-1],[2,3]]),6)
    def test_1976(self):
        solve=load_solution(1976)().countPaths
        self.assertEqual(solve(4,[[0,1,1],[0,2,1],[1,3,1],[2,3,1],[0,3,3]]),2)
        self.assertEqual(solve(2,[[0,1,10]]),1)
    def test_1977(self):
        solve=load_solution(1977)().numberOfCombinations
        self.assertEqual(solve('327'),2)
        self.assertEqual(solve('094'),0)
        self.assertEqual(solve('0'),0)
        def brute(s,prev=0):
            if not s:
                return 1
            if s[0]=='0':
                return 0
            return sum(brute(s[i:],int(s[:i])) for i in range(1,len(s)+1) if int(s[:i])>=prev)
        for chars in itertools.product('012',repeat=6):
            s=''.join(chars)
            self.assertEqual(solve(s),brute(s),s)
    def test_1979(self):
        solve=load_solution(1979)().findGCD
        self.assertEqual(solve([2,5,6,9,10]),2)
        self.assertEqual(solve([7,5,6,8,3]),1)
    def test_1980(self):
        solve=load_solution(1980)().findDifferentBinaryString
        for nums in [['01','10'],['00','01'],['111','011','001']]:
            result=solve(nums)
            self.assertEqual(len(result),len(nums))
            self.assertNotIn(result,nums)
