import unittest
from tests.helpers import load_solution
from itertools import product, combinations
from fractions import Fraction

class Backfill736To786Tests(unittest.TestCase):
    def test_736(self):
        f=load_solution(736)().evaluate
        self.assertEqual(f('(let x 2 (mult x (let x 3 y 4 (add x y))))'),14)
        self.assertEqual(f('(let x 3 x 2 x)'),2)
        self.assertEqual(f('(let x 1 y 2 x (add x y) (add x y))'),5)
        self.assertEqual(f('(let x 2 (add (let x 3 (let x 4 x)) x))'),6)
    def test_741(self):
        f=load_solution(741)().cherryPickup
        self.assertEqual(f([[0,1,-1],[1,0,-1],[1,1,1]]),5)
        self.assertEqual(f([[1,1,-1],[1,-1,1],[-1,1,1]]),0)
        self.assertEqual(f([[1]]),1)
    def test_749(self):
        f=load_solution(749)().containVirus
        self.assertEqual(f([[0,1,0,0,0,0,0,1],[0,1,0,0,0,0,0,1],[0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0]]),10)
        self.assertEqual(f([[1,1,1],[1,0,1],[1,1,1]]),4)
    def test_753(self):
        f=load_solution(753)().crackSafe
        for n,k in ((1,1),(1,4),(2,2),(3,3),(4,2)):
            s=f(n,k)
            self.assertEqual(len(s),k**n+n-1)
            self.assertEqual({s[i:i+n] for i in range(len(s)-n+1)},
                             {''.join(p) for p in product(map(str,range(k)),repeat=n)})
    def test_756(self):
        f=load_solution(756)().pyramidTransition
        self.assertTrue(f('BCD',['BCC','CDE','CEA','FFF']))
        self.assertFalse(f('AAAA',['AAB','AAC','BCD','BBE','DEF']))
    def test_757(self):
        f=load_solution(757)().intersectionSizeTwo
        self.assertEqual(f([[1,3],[1,4],[2,5],[3,5]]),3)
        self.assertEqual(f([[1,2],[2,3],[2,4],[4,5]]),5)
        self.assertEqual(f([[0,1],[1,2]]),3)
    def test_764(self):
        f=load_solution(764)().orderOfLargestPlusSign
        self.assertEqual(f(5,[[4,2]]),2)
        self.assertEqual(f(1,[[0,0]]),0)
        self.assertEqual(f(7,[]),4)
    def test_768(self):
        f=load_solution(768)().maxChunksToSorted
        self.assertEqual(f([5,4,3,2,1]),1)
        self.assertEqual(f([2,1,3,4,4]),4)
    def test_770(self):
        f=load_solution(770)().basicCalculatorIV
        self.assertEqual(f('e + 8 - a + 5',['e'],[1]),['-1*a','14'])
        self.assertEqual(f('(e + 8) * (e - 8)',[],[]),['1*e*e','-64'])
        self.assertEqual(f('a * b * c + b * a * c * 4',[],[]),['5*a*b*c'])
        self.assertEqual(f('7 - 7',[],[]),[])
    def test_777(self):
        f=load_solution(777)().canTransform
        self.assertTrue(f('RXXLRXRXL','XRLXXRRLX'))
        self.assertTrue(f('XL','LX'))
        self.assertFalse(f('LX','XL'))
        self.assertFalse(f('XR','RX'))
    def test_782(self):
        f=load_solution(782)().movesToChessboard
        self.assertEqual(f([[0,1,1,0],[0,1,1,0],[1,0,0,1],[1,0,0,1]]),2)
        self.assertEqual(f([[0,1],[1,0]]),0)
        self.assertEqual(f([[1,0],[1,0]]),-1)
    def test_786(self):
        f=load_solution(786)().kthSmallestPrimeFraction
        for arr in ([1,2,3,5],[1,7,11,17,23]):
            expected=sorted(combinations(arr,2),key=lambda p:Fraction(*p))
            self.assertEqual([tuple(f(arr,k)) for k in range(1,len(expected)+1)],expected)
