import random
import unittest
from itertools import combinations
from tests.helpers import load_solution, linked_list


class Batch1281To1300Tests(unittest.TestCase):
    def test_1281(self):
        f=load_solution(1281)().subtractProductAndSum
        self.assertEqual(f(234),15)
        self.assertEqual(f(4421),21)
        self.assertEqual(f(100000),-1)

    def test_1282(self):
        f=load_solution(1282)().groupThePeople
        sizes=[3,3,3,3,3,1,3]
        groups=f(sizes)
        self.assertEqual(sorted(x for g in groups for x in g),list(range(len(sizes))))
        self.assertTrue(all(sizes[x]==len(g) for g in groups for x in g))

    def test_1283(self):
        f=load_solution(1283)().smallestDivisor
        self.assertEqual(f([1,2,5,9],6),5)
        self.assertEqual(f([44,22,33,11,1],5),44)
        self.assertEqual(f([1]*50000,50000),1)

    def test_1284(self):
        f=load_solution(1284)().minFlips
        self.assertEqual(f([[0,0],[0,1]]),3)
        self.assertEqual(f([[0]]),0)
        self.assertEqual(f([[1,0,0],[1,0,0]]),-1)

    def test_1286(self):
        cls=load_solution(1286,"CombinationIterator")
        for k in (1,3,5):
            it=cls("abcde",k)
            result=[]
            while it.hasNext():
                result.append(it.next())
            self.assertEqual(result,["".join(c) for c in combinations("abcde",k)])

    def test_1287(self):
        f=load_solution(1287)().findSpecialInteger
        self.assertEqual(f([1,2,2,6,6,6,6,7,10]),6)
        self.assertEqual(f([1]),1)

    def test_1288(self):
        f=load_solution(1288)().removeCoveredIntervals
        self.assertEqual(f([[1,4],[3,6],[2,8]]),2)
        self.assertEqual(f([[1,4],[2,3]]),1)
        self.assertEqual(f([[1,2],[1,3]]),1)

    def test_1289(self):
        f=load_solution(1289)().minFallingPathSum
        self.assertEqual(f([[1,2,3],[4,5,6],[7,8,9]]),13)
        self.assertEqual(f([[7]]),7)
        self.assertEqual(f([[-1]*200 for _ in range(200)]),-200)

    def test_1290(self):
        f=load_solution(1290)().getDecimalValue
        self.assertEqual(f(linked_list([1,0,1])),5)
        self.assertEqual(f(linked_list([0])),0)

    def test_1291(self):
        f=load_solution(1291)().sequentialDigits
        self.assertEqual(f(100,300),[123,234])
        self.assertEqual(f(1000,13000),[1234,2345,3456,4567,5678,6789,12345])
        self.assertEqual(f(10**9,10**9),[])

    def test_1292(self):
        f=load_solution(1292)().maxSideLength
        self.assertEqual(f([[1,1,3,2,4,3,2]]*3,4),2)
        self.assertEqual(f([[2]*5 for _ in range(5)],1),0)
        rng=random.Random(1292)
        for _ in range(100):
            m,n=rng.randint(1,5),rng.randint(1,5)
            mat=[[rng.randrange(5) for _ in range(n)] for _ in range(m)]
            t=rng.randrange(25)
            expected=max((k for k in range(1,min(m,n)+1) if any(sum(mat[r][c] for r in range(i,i+k) for c in range(j,j+k))<=t for i in range(m-k+1) for j in range(n-k+1))),default=0)
            self.assertEqual(f(mat,t),expected)

    def test_1293(self):
        f=load_solution(1293)().shortestPath
        self.assertEqual(f([[0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,0,0]],1),6)
        self.assertEqual(f([[0,1,1],[1,1,1],[1,0,0]],1),-1)
        self.assertEqual(f([[0]],1),0)

    def test_1295(self):
        f=load_solution(1295)().findNumbers
        self.assertEqual(f([12,345,2,6,7896]),2)
        self.assertEqual(f([100000]),1)

    def test_1296(self):
        f=load_solution(1296)().isPossibleDivide
        self.assertTrue(f([1,2,3,3,4,4,5,6],4))
        self.assertTrue(f([3,2,1,2,3,4,3,4,5,9,10,11],3))
        self.assertFalse(f([1,2,3,4],3))
        self.assertFalse(f([1,1,2,3],2))

    def test_1297(self):
        f=load_solution(1297)().maxFreq
        self.assertEqual(f("aababcaab",2,3,4),2)
        self.assertEqual(f("aaaa",1,3,3),2)
        self.assertEqual(f("abc",1,2,3),0)

    def test_1298(self):
        f=load_solution(1298)().maxCandies
        self.assertEqual(f([1,0,1,0],[7,5,4,100],[[],[],[1],[]],[[1,2],[3],[],[]],[0]),16)
        self.assertEqual(f([1,0],[1,2],[[1],[]],[[1],[]],[0]),3)
        self.assertEqual(f([0],[10],[[]],[[]],[0]),0)

    def test_1299(self):
        f=load_solution(1299)().replaceElements
        self.assertEqual(f([17,18,5,4,6,1]),[18,6,6,6,1,-1])
        self.assertEqual(f([400]),[-1])

    def test_1300(self):
        f=load_solution(1300)().findBestValue
        self.assertEqual(f([4,9,3],10),3)
        self.assertEqual(f([2,3,5],10),5)
        self.assertEqual(f([60864,25176,27249,21296,20204],56803),11361)
        rng=random.Random(1300)
        for _ in range(100):
            a=[rng.randint(1,20) for _ in range(rng.randint(1,10))]
            target=rng.randint(1,100)
            self.assertEqual(f(a,target),min(range(max(a)+1),key=lambda k:(abs(sum(min(x,k) for x in a)-target),k)))
