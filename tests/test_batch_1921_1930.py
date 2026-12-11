import random
import unittest
from tests.helpers import load_solution


class Batch1921To1930Tests(unittest.TestCase):
    def test_1921(self):
        solve=load_solution(1921)().eliminateMaximum
        self.assertEqual(solve([1,3,4],[1,1,1]),3)
        self.assertEqual(solve([1,1,2,3],[1,1,1,1]),1)
    def test_1922(self):
        solve=load_solution(1922)().countGoodNumbers
        self.assertEqual(solve(1),5)
        self.assertEqual(solve(4),400)
        self.assertEqual(solve(50),564908303)
    def test_1923(self):
        solve=load_solution(1923)().longestCommonSubpath
        self.assertEqual(solve(5,[[0,1,2,3,4],[2,3,4],[4,0,1,2,3]]),2)
        rng=random.Random(1923)
        for _ in range(100):
            paths=[[rng.randrange(4) for _ in range(rng.randrange(1,9))] for _ in range(4)]
            sets=[{tuple(p[i:j]) for i in range(len(p)) for j in range(i+1,len(p)+1)} for p in paths]
            expected=max(map(len,set.intersection(*sets)),default=0)
            self.assertEqual(solve(4,paths),expected,paths)
    def test_1925(self):
        solve=load_solution(1925)().countTriples
        self.assertEqual(solve(5),2)
        self.assertEqual(solve(10),4)
    def test_1926(self):
        solve=load_solution(1926)().nearestExit
        self.assertEqual(solve([list('++.+' ),list('...+'),list('+++.')],[1,2]),1)
        self.assertEqual(solve([list('+++'),list('...'),list('+++')],[1,0]),2)
    def test_1927(self):
        solve=load_solution(1927)().sumGame
        self.assertFalse(solve('5023'))
        self.assertTrue(solve('25??'))
        self.assertFalse(solve('?3295???'))
    def test_1928(self):
        solve=load_solution(1928)().minCost
        edges=[[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]]
        fees=[5,1,2,20,20,3]
        self.assertEqual(solve(30,edges,fees),11)
        self.assertEqual(solve(29,edges,fees),48)
        self.assertEqual(solve(25,edges,fees),-1)
    def test_1929(self):
        self.assertEqual(load_solution(1929)().getConcatenation([1,2,1]),[1,2,1,1,2,1])
    def test_1930(self):
        solve=load_solution(1930)().countPalindromicSubsequence
        self.assertEqual(solve('aabca'),3)
        self.assertEqual(solve('adc'),0)
        self.assertEqual(solve('bbcbaba'),4)
