import random
import threading
import unittest
from collections import Counter
from itertools import product
from tests.helpers import load_solution


class Batch1221To1240Tests(unittest.TestCase):
    def test_1221(self):
        f=load_solution(1221)().balancedStringSplit
        self.assertEqual(f("RLRRLLRLRL"),4)
        self.assertEqual(f("RLRRRLLRLL"),2)
        self.assertEqual(f("LLLLRRRR"),1)

    def test_1222(self):
        f=load_solution(1222)().queensAttacktheKing
        self.assertCountEqual(f([[0,1],[1,0],[4,0],[0,4],[3,3],[2,4]],[0,0]),[[0,1],[1,0],[3,3]])
        self.assertCountEqual(f([[0,0],[1,1],[2,2],[3,4],[3,5],[4,4],[4,5]],[3,3]),[[2,2],[3,4],[4,4]])

    def test_1223(self):
        f=load_solution(1223)().dieSimulator
        self.assertEqual(f(2,[1,1,2,2,2,3]),34)
        self.assertEqual(f(2,[1]*6),30)
        self.assertEqual(f(3,[1,1,1,2,2,3]),181)
        self.assertEqual(f(5000,[1]*6),6*pow(5,4999,10**9+7)%(10**9+7))

    def test_1224(self):
        f=load_solution(1224)().maxEqualFreq
        self.assertEqual(f([2,2,1,1,5,3,3,5]),7)
        self.assertEqual(f([1,1,1,2,2,2,3,3,3,4,4,4,5]),13)
        self.assertEqual(f([1]*100000),100000)
        for n in range(2,8):
            for arr in product(range(1,4),repeat=n):
                expected=1
                for k in range(2,n+1):
                    if any(len(set(Counter(arr[:i]+arr[i+1:k]).values()))<=1 for i in range(k)):
                        expected=k
                self.assertEqual(f(list(arr)),expected)

    def test_1226(self):
        cls=load_solution(1226,"DiningPhilosophers");f=cls()
        held=set();guard=threading.Lock();errors=[];meals=[]
        def pick(i):
            with guard:
                if i in held:errors.append("double pick")
                held.add(i)
        def release(i):
            with guard:
                if i not in held:errors.append("invalid release")
                held.discard(i)
        def eat(i):
            with guard:
                if not {i,(i+1)%5}<=held:errors.append("missing fork")
                meals.append(i)
        def worker(i):
            for _ in range(60):
                f.wantsToEat(i,lambda:pick(i),lambda:pick((i+1)%5),lambda:eat(i),lambda:release(i),lambda:release((i+1)%5))
        threads=[threading.Thread(target=worker,args=(i,),daemon=True) for i in range(5)]
        for t in threads:t.start()
        for t in threads:t.join(2)
        self.assertFalse(any(t.is_alive() for t in threads))
        self.assertEqual(errors,[])
        self.assertEqual(Counter(meals),{i:60 for i in range(5)})
        self.assertEqual(held,set())

    def test_1227(self):
        f=load_solution(1227)().nthPersonGetsNthSeat
        self.assertEqual(f(1),1.0)
        self.assertEqual(f(100000),0.5)

    def test_1232(self):
        f=load_solution(1232)().checkStraightLine
        self.assertTrue(f([[1,2],[2,3],[3,4]]))
        self.assertFalse(f([[1,1],[2,2],[3,4]]))
        self.assertTrue(f([[1,1],[1,2],[1,100]]))

    def test_1233(self):
        f=load_solution(1233)().removeSubfolders
        self.assertCountEqual(f(["/a","/a/b","/c/d","/c/d/e","/c/f"]),["/a","/c/d","/c/f"])
        self.assertCountEqual(f(["/a/b/c","/a/b/ca","/a/b/d"]),["/a/b/c","/a/b/ca","/a/b/d"])

    def test_1234(self):
        f=load_solution(1234)().balancedString
        self.assertEqual(f("QWER"),0)
        self.assertEqual(f("QQWE"),1)
        self.assertEqual(f("QQQW"),2)
        self.assertEqual(f("Q"*100000),75000)

    def test_1235(self):
        f=load_solution(1235)().jobScheduling
        self.assertEqual(f([1,2,3,3],[3,4,5,6],[50,10,40,70]),120)
        self.assertEqual(f([1,2,3,4,6],[3,5,10,6,9],[20,20,100,70,60]),150)
        self.assertEqual(f([1,1,1],[2,3,4],[5,6,4]),6)

    def test_1237(self):
        f=load_solution(1237)().findSolution
        class Custom:
            def __init__(self,func):self.func=func;self.calls=0
            def f(self,x,y):
                self.calls+=1
                return self.func(x,y)
        plus=Custom(lambda x,y:x+y)
        self.assertEqual(f(plus,5),[[1,4],[2,3],[3,2],[4,1]])
        times=Custom(lambda x,y:x*y)
        self.assertEqual(f(times,5),[[1,5],[5,1]])
        self.assertLessEqual(times.calls,2000)

    def test_1238(self):
        f=load_solution(1238)().circularPermutation
        for n,start in [(1,1),(2,3),(3,2),(16,3333)]:
            result=f(n,start)
            self.assertEqual(result[0],start)
            self.assertEqual(set(result),set(range(1<<n)))
            self.assertTrue(all((a^b).bit_count()==1 for a,b in zip(result,result[1:]+result[:1])))

    def test_1239(self):
        f=load_solution(1239)().maxLength
        self.assertEqual(f(["un","iq","ue"]),4)
        self.assertEqual(f(["cha","r","act","ers"]),6)
        self.assertEqual(f(["abcdefghijklmnopqrstuvwxyz"]),26)
        self.assertEqual(f(["aa","bb"]),0)

    def test_1240(self):
        f=load_solution(1240)().tilingRectangle
        self.assertEqual(f(2,3),3)
        self.assertEqual(f(5,8),5)
        self.assertEqual(f(11,13),6)
        self.assertEqual(f(13,13),1)
        self.assertEqual(f(1,13),13)
