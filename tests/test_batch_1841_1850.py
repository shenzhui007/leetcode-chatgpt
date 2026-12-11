import random
import unittest
from tests.helpers import load_solution


class Batch1841To1850Tests(unittest.TestCase):
    def test_1844(self):
        solve=load_solution(1844)().replaceDigits
        self.assertEqual(solve('a1c1e1'),'abcdef')
        self.assertEqual(solve('a1b2c3d4e'),'abbdcfdhe')
    def test_1845(self):
        manager=load_solution(1845,'SeatManager')(5)
        self.assertEqual(manager.reserve(),1)
        self.assertEqual(manager.reserve(),2)
        manager.unreserve(2)
        self.assertEqual([manager.reserve() for _ in range(4)],[2,3,4,5])
    def test_1846(self):
        solve=load_solution(1846)().maximumElementAfterDecrementingAndRearranging
        self.assertEqual(solve([2,2,1,2,1]),2)
        self.assertEqual(solve([100,1,1000]),3)
    def test_1847(self):
        solve=load_solution(1847)().closestRoom
        self.assertEqual(solve([[2,2],[1,2],[3,2]],[[3,1],[3,3],[5,2]]),[3,-1,3])
        rng=random.Random(1847)
        rooms=[[i,rng.randrange(1,20)] for i in rng.sample(range(1,100),20)]
        queries=[[rng.randrange(1,100),rng.randrange(1,22)] for _ in range(100)]
        self.assertEqual(solve(rooms,queries),[min((i for i,s in rooms if s>=q),key=lambda i:(abs(i-p),i),default=-1) for p,q in queries])
    def test_1848(self):
        solve=load_solution(1848)().getMinDistance
        self.assertEqual(solve([1,2,3,4,5],5,3),1)
        self.assertEqual(solve([1],1,0),0)
    def test_1849(self):
        solve=load_solution(1849)().splitString
        self.assertFalse(solve('1234'))
        self.assertTrue(solve('050043'))
        self.assertTrue(solve('9080701') is False)
        self.assertTrue(solve('1000'))
    def test_1850(self):
        solve=load_solution(1850)().getMinSwaps
        self.assertEqual(solve('5489355142',4),2)
        self.assertEqual(solve('11112',4),4)
        self.assertEqual(solve('00123',1),1)
