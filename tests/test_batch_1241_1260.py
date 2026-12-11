import random
import unittest
from tests.helpers import load_solution


class Batch1241To1260Tests(unittest.TestCase):
    def test_1247(self):
        f=load_solution(1247)().minimumSwap
        self.assertEqual(f("xx","yy"),1)
        self.assertEqual(f("xy","yx"),2)
        self.assertEqual(f("xx","xy"),-1)
        self.assertEqual(f("xy","xy"),0)

    def test_1248(self):
        f=load_solution(1248)().numberOfSubarrays
        self.assertEqual(f([1,1,2,1,1],3),2)
        self.assertEqual(f([2,4,6],1),0)
        self.assertEqual(f([2,2,2,1,2,2,1,2,2,2],2),16)
        rng=random.Random(1248)
        for _ in range(100):
            a=[rng.randint(1,10) for _ in range(rng.randint(1,15))];k=rng.randint(1,len(a))
            self.assertEqual(f(a,k),sum(sum(x%2 for x in a[i:j])==k for i in range(len(a)) for j in range(i+1,len(a)+1)))

    def test_1249(self):
        f=load_solution(1249)().minRemoveToMakeValid
        self.assertEqual(f("lee(t(c)o)de)"),"lee(t(c)o)de")
        self.assertEqual(f("a)b(c)d"),"ab(c)d")
        self.assertEqual(f("))(("),"")
        self.assertEqual(f("("*50000+"a"),"a")

    def test_1250(self):
        f=load_solution(1250)().isGoodArray
        self.assertTrue(f([12,5,7,23]))
        self.assertTrue(f([29,6,10]))
        self.assertFalse(f([3,6]))
        self.assertFalse(f([2]*100000))

    def test_1252(self):
        f=load_solution(1252)().oddCells
        self.assertEqual(f(2,3,[[0,1],[1,1]]),6)
        self.assertEqual(f(2,2,[[1,1],[0,0]]),0)
        self.assertEqual(f(1,1,[[0,0]]),0)

    def test_1253(self):
        f=load_solution(1253)().reconstructMatrix
        for upper,lower,cols in [(2,1,[1,1,1]),(5,5,[2,1,2,0,1,0,1,2,0,1]),(0,0,[0])]:
            a,b=f(upper,lower,cols)
            self.assertEqual((sum(a),sum(b)),(upper,lower))
            self.assertEqual([x+y for x,y in zip(a,b)],cols)
        self.assertEqual(f(2,3,[2,2,1,1]),[])

    def test_1254(self):
        f=load_solution(1254)().closedIsland
        self.assertEqual(f([[1,1,1],[1,0,1],[1,1,1]]),1)
        self.assertEqual(f([[0]*100 for _ in range(100)]),0)
        self.assertEqual(f([[1,1,1,1,1],[1,0,1,0,1],[1,1,1,1,1]]),2)

    def test_1255(self):
        f=load_solution(1255)().maxScoreWords
        self.assertEqual(f(["dog","cat","dad","good"],list("aacdddgoo"),[1,0,9,5,0,0,3,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0]),23)
        self.assertEqual(f(["a","a"],["a"],[1]*26),1)
        self.assertEqual(f(["aa"],["b"],[1]*26),0)

    def test_1260(self):
        f=load_solution(1260)().shiftGrid
        self.assertEqual(f([[1,2,3],[4,5,6],[7,8,9]],1),[[9,1,2],[3,4,5],[6,7,8]])
        self.assertEqual(f([[1,2],[3,4]],4),[[1,2],[3,4]])
        self.assertEqual(f([[1]],100),[[1]])
