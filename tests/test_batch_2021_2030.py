import itertools
import unittest
from tests.helpers import load_solution


class Batch2021To2030Tests(unittest.TestCase):
    def test_2022(self):
        solve=load_solution(2022)().construct2DArray
        self.assertEqual(solve([1,2,3,4],2,2),[[1,2],[3,4]])
        self.assertEqual(solve([1,2],1,1),[])
    def test_2023(self):
        solve=load_solution(2023)().numOfPairs
        self.assertEqual(solve(['777','7','77','77'],'7777'),4)
        self.assertEqual(solve(['123','4','12','34'],'1234'),2)
        self.assertEqual(solve(['1','1','1'],'11'),6)
    def test_2024(self):
        solve=load_solution(2024)().maxConsecutiveAnswers
        self.assertEqual(solve('TTFF',2),4)
        self.assertEqual(solve('TFFT',1),3)
        self.assertEqual(solve('TTFTTFTT',1),5)
    def test_2025(self):
        solve=load_solution(2025)().waysToPartition
        self.assertEqual(solve([2,-1,2],3),1)
        self.assertEqual(solve([0,0,0],1),2)
        for nums in itertools.product(range(-1,2),repeat=5):
            for k in (-2,0,2):
                candidates=[nums]+[nums[:i]+(k,)+nums[i+1:] for i in range(len(nums))]
                expected=max(sum(sum(x[:j])==sum(x[j:]) for j in range(1,len(x))) for x in candidates)
                self.assertEqual(solve(nums,k),expected)
    def test_2027(self):
        solve=load_solution(2027)().minimumMoves
        self.assertEqual(solve('XXX'),1)
        self.assertEqual(solve('XXOX'),2)
        self.assertEqual(solve('OOOO'),0)
    def test_2028(self):
        solve=load_solution(2028)().missingRolls
        self.assertEqual(solve([3,2,4,3],4,2),[6,6])
        self.assertEqual(solve([1,2,3,4],6,4),[])
        result=solve([1,5,6],3,4)
        self.assertEqual(sum(result),9)
        self.assertTrue(all(1<=x<=6 for x in result))
    def test_2029(self):
        solve=load_solution(2029)().stoneGameIX
        self.assertTrue(solve([2,1]))
        self.assertFalse(solve([2]))
        self.assertFalse(solve([5,1,2,4,3]))
        self.assertTrue(solve([1,1,1,3]))
    def test_2030(self):
        solve=load_solution(2030)().smallestSubsequence
        self.assertEqual(solve('leet',3,'e',1),'eet')
        self.assertEqual(solve('leetcode',4,'e',2),'ecde')
        for chars in itertools.product('abc',repeat=6):
            s=''.join(chars)
            for letter in 'abc':
                if s.count(letter)==0:
                    continue
                candidates=[''.join(t) for t in itertools.combinations(s,3) if t.count(letter)>=1]
                self.assertEqual(solve(s,3,letter,1),min(candidates))
