import unittest
from itertools import permutations
from tests.helpers import load_solution

class Backfill600To685Tests(unittest.TestCase):
    def test_600(self):
        f = load_solution(600)().findIntegers
        for n in range(200):
            self.assertEqual(f(n), sum('11' not in bin(x) for x in range(n+1)))
    def test_624(self):
        f = load_solution(624)().maxDistance
        self.assertEqual(f([[1,2,3],[4,5],[1,2,3]]),4)
        self.assertEqual(f([[-10,10],[0]]),10)
    def test_629(self):
        f = load_solution(629)().kInversePairs
        for n in range(1,7):
            counts = [0]*(n*(n-1)//2+1)
            for p in permutations(range(n)):
                counts[sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))]+=1
            self.assertEqual([f(n,k) for k in range(len(counts))],counts)
    def test_640(self):
        f = load_solution(640)().solveEquation
        self.assertEqual(f('x+5-3+x=6+x-2'),'x=2')
        self.assertEqual(f('x=x'),'Infinite solutions')
        self.assertEqual(f('2x=x'),'x=0')
        self.assertEqual(f('-x=-2'),'x=2')
        self.assertEqual(f('x=x+1'),'No solution')
    def test_645(self):
        f = load_solution(645)().findErrorNums
        self.assertEqual(f([1,2,2,4]),[2,3])
        self.assertEqual(f([2,2]),[2,1])
    def test_672(self):
        f = load_solution(672)().flipLights
        self.assertEqual([f(n,1) for n in (1,2,3)],[2,3,4])
        self.assertEqual(f(100,3),8)
        self.assertEqual(f(100,0),1)
    def test_679(self):
        f = load_solution(679)().judgePoint24
        self.assertTrue(f([4,1,8,7]))
        self.assertTrue(f([3,3,8,8]))
        self.assertFalse(f([1,2,1,2]))
    def test_685(self):
        f = load_solution(685)().findRedundantDirectedConnection
        self.assertEqual(f([[1,2],[1,3],[2,3]]),[2,3])
        self.assertEqual(f([[1,2],[2,3],[3,4],[4,1],[1,5]]),[4,1])
        self.assertEqual(f([[2,1],[3,1],[4,2],[1,4]]),[2,1])
