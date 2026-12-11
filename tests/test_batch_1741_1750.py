import itertools
import unittest
from tests.helpers import load_solution


class Batch1741To1750Tests(unittest.TestCase):
    def test_1742(self):
        solve=load_solution(1742)().countBalls
        self.assertEqual(solve(1,10),2)
        self.assertEqual(solve(5,15),2)
        self.assertEqual(solve(19,28),2)
    def test_1743(self):
        solve=load_solution(1743)().restoreArray
        for pairs in [[[2,1],[3,4],[3,2]],[[4,-2],[1,4],[-3,1]],[[100000,-100000]]]:
            result=solve(pairs)
            self.assertEqual(len(result),len(pairs)+1)
            self.assertEqual({frozenset(x) for x in pairs},{frozenset(x) for x in zip(result,result[1:])})
    def test_1744(self):
        solve=load_solution(1744)().canEat
        self.assertEqual(solve([7,4,5,3,8],[[0,2,2],[4,2,4],[2,13,1000000000]]),[True,False,True])
        self.assertEqual(solve([1,1],[[0,1,1],[1,0,1],[1,0,2]]),[False,False,True])
    def test_1745(self):
        solve=load_solution(1745)().checkPartitioning
        self.assertTrue(solve('abcbdd'))
        self.assertFalse(solve('bcbddxy'))
        for n in range(3,9):
            for chars in itertools.product('ab',repeat=n):
                s=''.join(chars)
                expected=any(all(x==x[::-1] for x in [s[:i],s[i:j],s[j:]])
                             for i in range(1,n-1) for j in range(i+1,n))
                self.assertEqual(solve(s),expected)
    def test_1748(self):
        solve=load_solution(1748)().sumOfUnique
        self.assertEqual(solve([1,2,3,2]),4)
        self.assertEqual(solve([1,1,1,1,1]),0)
    def test_1749(self):
        solve=load_solution(1749)().maxAbsoluteSum
        self.assertEqual(solve([1,-3,2,3,-4]),5)
        self.assertEqual(solve([2,-5,1,-4,3,-2]),8)
        self.assertEqual(solve([-5]),5)
    def test_1750(self):
        solve=load_solution(1750)().minimumLength
        self.assertEqual(solve('ca'),2)
        self.assertEqual(solve('cabaabac'),0)
        self.assertEqual(solve('aabccabba'),3)
        self.assertEqual(solve('a'),1)
        self.assertEqual(solve('aaa'),0)
