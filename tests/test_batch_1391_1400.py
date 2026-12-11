import unittest
from tests.helpers import load_solution
from itertools import product
from string import ascii_lowercase

class Batch1391To1400Tests(unittest.TestCase):
    def test_1391(self):
        f=load_solution(1391)().hasValidPath
        self.assertTrue(f([[2,4,3],[6,5,2]]))
        self.assertFalse(f([[1,2,1],[1,2,1]]))
        self.assertTrue(f([[4]]))
    def test_1392(self):
        f=load_solution(1392)().longestPrefix
        self.assertEqual(f('level'),'l')
        self.assertEqual(f('ababab'),'abab')
        self.assertEqual(f('aaaa'),'aaa')
        self.assertEqual(f('a'),'')
    def test_1394(self):
        f=load_solution(1394)().findLucky
        self.assertEqual(f([2,2,3,4]),2)
        self.assertEqual(f([1,2,2,3,3,3]),3)
        self.assertEqual(f([2,2,2,3,3]),-1)
    def test_1395(self):
        f=load_solution(1395)().numTeams
        self.assertEqual(f([2,5,3,4,1]),3)
        self.assertEqual(f([1,2,3,4]),4)
        self.assertEqual(f([2,1,3]),0)
    def test_1396(self):
        h=load_solution(1396,'UndergroundSystem')()
        h.checkIn(1,'A',0);h.checkIn(2,'A',2)
        h.checkOut(2,'B',5);h.checkOut(1,'B',7)
        self.assertEqual(h.getAverageTime('A','B'),5)
        h.checkIn(1,'B',8);h.checkOut(1,'A',10)
        self.assertEqual(h.getAverageTime('B','A'),2)
    def test_1397(self):
        f=load_solution(1397)().findGoodStrings
        self.assertEqual(f(2,'aa','da','b'),51)
        self.assertEqual(f(8,'leetcode','leetgoes','leet'),0)
        for lo,hi,evil in [('aaa','caa','ab'),('aaa','zzz','aa'),('aaa','acc','aba')]:
            expected=0
            for p in product(ascii_lowercase,repeat=3):
                s=''.join(p)
                expected+=lo<=s<=hi and evil not in s
            self.assertEqual(f(3,lo,hi,evil),expected)
    def test_1399(self):
        f=load_solution(1399)().countLargestGroup
        self.assertEqual(f(13),4)
        self.assertEqual(f(2),2)
    def test_1400(self):
        f=load_solution(1400)().canConstruct
        self.assertTrue(f('annabelle',2))
        self.assertFalse(f('leetcode',3))
        self.assertTrue(f('true',4))
        self.assertFalse(f('x',2))
