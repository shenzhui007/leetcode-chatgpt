import itertools
import unittest
from tests.helpers import load_solution


class Batch1871To1880Tests(unittest.TestCase):
    def test_1871(self):
        solve=load_solution(1871)().canReach
        self.assertTrue(solve('011010',2,3))
        self.assertFalse(solve('01101110',2,3))
        self.assertTrue(solve('0'*10000,1,2))
    def test_1872(self):
        solve=load_solution(1872)().stoneGameVIII
        self.assertEqual(solve([-1,2,-3,4,-5]),5)
        self.assertEqual(solve([7,-6,5,10,5,-2,-6]),13)
        self.assertEqual(solve([-10,-12]),-22)
    def test_1876(self):
        solve=load_solution(1876)().countGoodSubstrings
        self.assertEqual(solve('xyzzaz'),1)
        self.assertEqual(solve('aababcabc'),4)
    def test_1877(self):
        solve=load_solution(1877)().minPairSum
        self.assertEqual(solve([3,5,2,3]),7)
        self.assertEqual(solve([3,5,4,2,4,6]),8)
    def test_1878(self):
        solve=load_solution(1878)().getBiggestThree
        self.assertEqual(solve([[3,4,5,1,3],[3,3,4,2,3],[20,30,200,40,10],[1,5,5,4,1],[4,3,2,2,5]]),[228,216,211])
        self.assertEqual(solve([[7,7,7]]),[7])
    def test_1879(self):
        solve=load_solution(1879)().minimumXORSum
        self.assertEqual(solve([1,2],[2,3]),2)
        self.assertEqual(solve([1,0,3],[5,3,4]),8)
        a=[8,4,6,3];b=[5,2,6,0]
        self.assertEqual(solve(a,b),min(sum(x^y for x,y in zip(a,p)) for p in itertools.permutations(b)))
    def test_1880(self):
        solve=load_solution(1880)().isSumEqual
        self.assertTrue(solve('acb','cba','cdb'))
        self.assertFalse(solve('aaa','a','aab'))
        self.assertTrue(solve('aaa','a','aaaa'))
