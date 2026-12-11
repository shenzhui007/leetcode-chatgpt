import unittest
from tests.helpers import load_solution
from itertools import product

class Batch1351To1360Tests(unittest.TestCase):
    def test_1351(self):
        f=load_solution(1351)().countNegatives
        self.assertEqual(f([[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]),8)
        self.assertEqual(f([[3,2],[-1,-2]]),2)
        self.assertEqual(f([[-1,-1],[-1,-1]]),4)
    def test_1352(self):
        h=load_solution(1352,'ProductOfNumbers')()
        for x in (3,0,2,5,4):h.add(x)
        self.assertEqual([h.getProduct(k) for k in (2,3,4)],[20,40,0])
        h.add(8)
        self.assertEqual(h.getProduct(2),32)
    def test_1353(self):
        f=load_solution(1353)().maxEvents
        self.assertEqual(f([[1,2],[2,3],[3,4],[1,2]]),4)
        self.assertEqual(f([[1,1],[1,1],[100000,100000]]),2)
    def test_1354(self):
        f=load_solution(1354)().isPossible
        self.assertTrue(f([9,3,5]))
        self.assertFalse(f([1,1,1,2]))
        self.assertTrue(f([8,5]))
        self.assertFalse(f([2]))
        self.assertTrue(f([1,10**9]))
    def test_1356(self):
        f=load_solution(1356)().sortByBits
        self.assertEqual(f([0,1,2,3,4,5,6,7,8]),[0,1,2,4,8,3,5,6,7])
    def test_1357(self):
        h=load_solution(1357,'Cashier')(2,20,[1,2],[10,5])
        self.assertEqual(h.getBill([1,2],[2,1]),25)
        self.assertEqual(h.getBill([2],[5]),20)
        self.assertEqual(h.getBill([1],[1]),10)
    def test_1358(self):
        f=load_solution(1358)().numberOfSubstrings
        for n in range(1,7):
            for p in product('abc',repeat=n):
                s=''.join(p)
                self.assertEqual(f(s),sum(len(set(s[i:j]))==3 for i in range(n) for j in range(i+1,n+1)))
    def test_1359(self):
        f=load_solution(1359)().countOrders
        self.assertEqual([f(i) for i in (1,2,3,4)],[1,6,90,2520])
    def test_1360(self):
        f=load_solution(1360)().daysBetweenDates
        self.assertEqual(f('2020-02-28','2020-03-01'),2)
        self.assertEqual(f('2019-06-29','2019-06-30'),1)
        self.assertEqual(f('2020-01-01','2019-12-31'),1)
