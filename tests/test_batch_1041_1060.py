from collections import Counter
from itertools import product
import random
import unittest
from tests.helpers import load_solution


class Batch1041To1060Tests(unittest.TestCase):
    def test_1041(self):
        f=load_solution(1041)().isRobotBounded
        self.assertTrue(f("GGLLGG"))
        self.assertFalse(f("GG"))
        self.assertTrue(f("GL"))
        self.assertFalse(f("GLR"))

    def test_1042(self):
        f=load_solution(1042)().gardenNoAdj
        for n,paths in [(3,[[1,2],[2,3],[3,1]]),(4,[[1,2],[2,3],[3,4],[4,1],[1,3],[2,4]]),(10000,[])]:
            result=f(n,paths)
            self.assertEqual(len(result),n)
            self.assertTrue(all(1<=c<=4 for c in result))
            self.assertTrue(all(result[u-1]!=result[v-1] for u,v in paths))

    def test_1043(self):
        f=load_solution(1043)().maxSumAfterPartitioning
        self.assertEqual(f([1,15,7,9,2,5,10],3),84)
        self.assertEqual(f([1,4,1,5,7,3,6,1,9,9,3],4),83)
        self.assertEqual(f([0],1),0)
        self.assertEqual(f([1,2,3],3),9)

    def test_1044(self):
        f=load_solution(1044)().longestDupSubstring
        self.assertEqual(f("banana"),"ana")
        self.assertEqual(f("abcd"),"")
        self.assertEqual(f("a"*30000),"a"*29999)

    def test_1046(self):
        f=load_solution(1046)().lastStoneWeight
        self.assertEqual(f([2,7,4,1,8,1]),1)
        self.assertEqual(f([2,2]),0)
        self.assertEqual(f([5]),5)

    def test_1047(self):
        f=load_solution(1047)().removeDuplicates
        self.assertEqual(f("abbaca"),"ca")
        self.assertEqual(f("azxxzy"),"ay")
        self.assertEqual(f("a"*100000),"")

    def test_1048(self):
        f=load_solution(1048)().longestStrChain
        self.assertEqual(f(["a","b","ba","bca","bda","bdca"]),4)
        self.assertEqual(f(["xbc","pcxbcf","xb","cxbc","pcxbc"]),5)
        self.assertEqual(f(["abcd","dbqca"]),1)

    def test_1049(self):
        f=load_solution(1049)().lastStoneWeightII
        self.assertEqual(f([2,7,4,1,8,1]),1)
        self.assertEqual(f([31,26,33,21,40]),5)
        self.assertEqual(f([100]*30),0)

    def test_1051(self):
        f=load_solution(1051)().heightChecker
        self.assertEqual(f([1,1,4,2,1,3]),3)
        self.assertEqual(f([5,1,2,3,4]),5)
        self.assertEqual(f([1,2,3,4,5]),0)

    def test_1052(self):
        f=load_solution(1052)().maxSatisfied
        self.assertEqual(f([1,0,1,2,1,1,7,5],[0,1,0,1,0,1,0,1],3),16)
        self.assertEqual(f([1],[0],1),1)
        self.assertEqual(f([1,2],[1,1],2),3)

    def test_1053(self):
        f=load_solution(1053)().prevPermOpt1
        self.assertEqual(f([3,2,1]),[3,1,2])
        self.assertEqual(f([1,1,5]),[1,1,5])
        self.assertEqual(f([1,9,4,6,7]),[1,7,4,6,9])
        self.assertEqual(f([3,1,1,3]),[1,3,1,3])

    def test_1054(self):
        f=load_solution(1054)().rearrangeBarcodes
        for inp in [[1,1,1,2,2,2],[1,1,1,1,2,2,3,3],[1],[1,1,1,2,3],[1]*5000+[2]*5000]:
            out=f(inp)
            self.assertEqual(Counter(inp),Counter(out))
            self.assertTrue(all(a!=b for a,b in zip(out,out[1:])))

    def test_randomized_duplicate_substring(self):
        f=load_solution(1044)().longestDupSubstring
        rng=random.Random(1044)
        for _ in range(300):
            s="".join(rng.choice("abc") for _ in range(rng.randint(2,16)))
            answer=f(s)
            expected=max((k for k in range(1,len(s)) if len({s[i:i+k] for i in range(len(s)-k+1)})<len(s)-k+1),default=0)
            self.assertEqual(len(answer),expected)
            if answer:
                self.assertGreaterEqual(sum(s.startswith(answer,i) for i in range(len(s))),2)

    def test_exhaustive_previous_permutation(self):
        f=load_solution(1053)().prevPermOpt1
        for n in range(1,7):
            for raw in product(range(1,4),repeat=n):
                candidates=[]
                for i in range(n):
                    for j in range(i+1,n):
                        item=list(raw)
                        item[i],item[j]=item[j],item[i]
                        if tuple(item)<raw:
                            candidates.append(item)
                self.assertEqual(f(list(raw)),max(candidates,default=list(raw)))

    def test_randomized_stone_partitions(self):
        f=load_solution(1049)().lastStoneWeightII
        rng=random.Random(1049)
        for _ in range(100):
            data=[rng.randint(1,10) for _ in range(rng.randint(1,10))]
            expected=min(abs(sum(s*x for s,x in zip(signs,data))) for signs in product((-1,1),repeat=len(data)))
            self.assertEqual(f(data),expected)
