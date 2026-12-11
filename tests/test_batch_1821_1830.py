import itertools
import random
import unittest
from tests.helpers import load_solution


class Batch1821To1830Tests(unittest.TestCase):
    def test_1822(self):
        solve=load_solution(1822)().arraySign
        self.assertEqual(solve([-1,-2,-3,-4,3,2,1]),1)
        self.assertEqual(solve([1,5,0,2,-3]),0)
        self.assertEqual(solve([-1,1,-1,1,-1]),-1)
    def test_1823(self):
        solve=load_solution(1823)().findTheWinner
        self.assertEqual(solve(5,2),3)
        self.assertEqual(solve(6,5),1)
    def test_1824(self):
        solve=load_solution(1824)().minSideJumps
        self.assertEqual(solve([0,1,2,3,0]),2)
        self.assertEqual(solve([0,1,1,3,3,0]),0)
        self.assertEqual(solve([0,2,1,0,3,0]),2)
    def test_1825(self):
        cls=load_solution(1825,'MKAverage')
        for m,k in [(3,1),(7,2),(11,4)]:
            avg=cls(m,k)
            rng=random.Random(1825)
            values=[]
            for _ in range(100):
                value=rng.choice([1,2,10,100000,rng.randrange(1,100001)])
                values.append(value)
                avg.addElement(value)
                expected=-1 if len(values)<m else sum(sorted(values[-m:])[k:m-k])//(m-2*k)
                self.assertEqual(avg.calculateMKAverage(),expected)
    def test_1827(self):
        solve=load_solution(1827)().minOperations
        self.assertEqual(solve([1,1,1]),3)
        self.assertEqual(solve([1,5,2,4,1]),14)
    def test_1828(self):
        solve=load_solution(1828)().countPoints
        self.assertEqual(solve([[1,3],[3,3],[5,3],[2,2]],[[2,3,1],[4,3,1],[1,1,2]]),[3,2,2])
    def test_1829(self):
        solve=load_solution(1829)().getMaximumXor
        self.assertEqual(solve([0,1,1,3],2),[0,3,2,3])
        self.assertEqual(solve([2,3,4,7],3),[5,2,6,5])
    def test_1830(self):
        solve=load_solution(1830)().makeStringSorted
        self.assertEqual(solve('cba'),5)
        self.assertEqual(solve('aabaa'),2)
        for i,p in enumerate(sorted(set(itertools.permutations('aabbc')))):
            self.assertEqual(solve(''.join(p)),i)
