import unittest
from tests.helpers import load_solution
from unittest.mock import patch
from itertools import combinations
from random import Random

class Backfill689To721Tests(unittest.TestCase):
    def test_689(self):
        f=load_solution(689)().maxSumOfThreeSubarrays
        self.assertEqual(f([1,2,1,2,6,7,5,1],2),[0,3,5])
        self.assertEqual(f([1]*8,2),[0,2,4])
    def test_691(self):
        f=load_solution(691)().minStickers
        self.assertEqual(f(['with','example','science'],'thehat'),3)
        self.assertEqual(f(['notice','possible'],'basicbasic'),-1)
    def test_697(self):
        f=load_solution(697)().findShortestSubArray
        self.assertEqual(f([1,2,2,3,1]),2)
        self.assertEqual(f([1,2,2,3,1,4,2]),6)
    def test_698(self):
        f=load_solution(698)().canPartitionKSubsets
        self.assertTrue(f([4,3,2,3,5,2,1],4))
        self.assertFalse(f([1,2,3,4],3))
        self.assertFalse(f([2,2,2,2,3,4,5],4))
    def test_706(self):
        h=load_solution(706,'MyHashMap')()
        h.put(1,2);h.put(1010,4);h.put(1,5)
        self.assertEqual(h.get(1),5)
        self.assertEqual(h.get(1010),4)
        h.remove(1)
        self.assertEqual(h.get(1),-1)
        self.assertEqual(h.get(1010),4)
    def test_710(self):
        h=load_solution(710)(7,[2,3,5])
        with patch('random.randrange',side_effect=range(4)):
            self.assertEqual({h.pick() for _ in range(4)},{0,1,4,6})
    def test_715(self):
        h=load_solution(715,'RangeModule')()
        rng=Random(11); active=set()
        for _ in range(300):
            l,r=sorted(rng.sample(range(1,25),2))
            q=set(range(l,r)); action=rng.randrange(3)
            if action==0:
                h.addRange(l,r);active|=q
            elif action==1:
                h.removeRange(l,r);active-=q
            else:
                self.assertEqual(h.queryRange(l,r),q<=active)
    def test_721(self):
        f=load_solution(721)().accountsMerge
        self.assertEqual(sorted(f([['A','x','y'],['A','z','y'],['A','k'],['B','q']])),
                         [['A','k'],['A','x','y','z'],['B','q']])
