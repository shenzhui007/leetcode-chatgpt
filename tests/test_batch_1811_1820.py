import itertools
import random
import unittest
from math import gcd
from tests.helpers import load_solution


class Batch1811To1820Tests(unittest.TestCase):
    def test_1812(self):
        solve=load_solution(1812)().squareIsWhite
        self.assertFalse(solve('a1'))
        self.assertTrue(solve('h3'))
        self.assertFalse(solve('c7'))
    def test_1813(self):
        solve=load_solution(1813)().areSentencesSimilar
        self.assertTrue(solve('My name is Haley','My Haley'))
        self.assertFalse(solve('of','A lot of words'))
        self.assertTrue(solve('Eating right now','Eating'))
    def test_1814(self):
        solve=load_solution(1814)().countNicePairs
        self.assertEqual(solve([42,11,1,97]),2)
        self.assertEqual(solve([13,10,35,24,76]),4)
    def test_1815(self):
        solve=load_solution(1815)().maxHappyGroups
        self.assertEqual(solve(3,[1,2,3,4,5,6]),4)
        self.assertEqual(solve(4,[1,3,2,5,2,2,1,6]),4)
        rng=random.Random(1815)
        for _ in range(15):
            b=rng.randrange(2,8)
            a=[rng.randrange(1,10) for _ in range(6)]
            expected=max(sum(sum(p[:i])%b==0 for i in range(len(a))) for p in itertools.permutations(a))
            self.assertEqual(solve(b,a),expected,(b,a))
    def test_1816(self):
        solve=load_solution(1816)().truncateSentence
        self.assertEqual(solve('Hello how are you Contestant',4),'Hello how are you')
    def test_1817(self):
        solve=load_solution(1817)().findingUsersActiveMinutes
        self.assertEqual(solve([[0,5],[1,2],[0,2],[0,5],[1,3]],5),[0,2,0,0,0])
    def test_1818(self):
        solve=load_solution(1818)().minAbsoluteSumDiff
        self.assertEqual(solve([1,7,5],[2,3,5]),3)
        self.assertEqual(solve([2,4,6,8,10],[2,4,6,8,10]),0)
    def test_1819(self):
        solve=load_solution(1819)().countDifferentSubsequenceGCDs
        self.assertEqual(solve([6,10,3]),5)
        self.assertEqual(solve([5,15,40,5,6]),7)
        values=[4,6,12,15,20]
        expected={gcd(*subset) for size in range(1,len(values)+1) for subset in itertools.combinations(values,size)}
        self.assertEqual(solve(values),len(expected))
