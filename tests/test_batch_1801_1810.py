import random
import unittest
from tests.helpers import load_solution


class Batch1801To1810Tests(unittest.TestCase):
    def test_1801(self):
        solve=load_solution(1801)().getNumberOfBacklogOrders
        self.assertEqual(solve([[10,5,0],[15,2,1],[25,1,1],[30,4,0]]),6)
        self.assertEqual(solve([[7,1000000000,1],[15,3,0],[5,999999995,0],[5,1,1]]),999999984)
    def test_1802(self):
        solve=load_solution(1802)().maxValue
        self.assertEqual(solve(4,2,6),2)
        self.assertEqual(solve(6,1,10),3)
        self.assertEqual(solve(1,0,10**9),10**9)
    def test_1803(self):
        solve=load_solution(1803)().countPairs
        self.assertEqual(solve([1,4,2,7],2,6),6)
        self.assertEqual(solve([9,8,4,2,1],5,14),8)
        rng=random.Random(1803)
        for _ in range(50):
            values=[rng.randrange(32) for _ in range(10)]
            low=rng.randrange(32)
            high=rng.randrange(low,32)
            self.assertEqual(solve(values,low,high),sum(low<=a^b<=high for i,a in enumerate(values) for b in values[i+1:]))
    def test_1805(self):
        solve=load_solution(1805)().numDifferentIntegers
        self.assertEqual(solve('a123bc34d8ef34'),3)
        self.assertEqual(solve('a1b01c001'),1)
        self.assertEqual(solve('0a00b000'),1)
    def test_1806(self):
        solve=load_solution(1806)().reinitializePermutation
        self.assertEqual([solve(n) for n in [2,4,6]],[1,2,4])
    def test_1807(self):
        solve=load_solution(1807)().evaluate
        self.assertEqual(solve('(name)is(age)yearsold',[['name','bob'],['age','two']]),'bobistwoyearsold')
        self.assertEqual(solve('hi(name)',[['a','b']]),'hi?')
    def test_1808(self):
        solve=load_solution(1808)().maxNiceDivisors
        self.assertEqual([solve(n) for n in range(1,9)],[1,2,3,4,6,9,12,18])
