import random
import unittest
from collections import Counter
from itertools import product
from tests.helpers import load_solution,TreeNode


class Batch1141To1160Tests(unittest.TestCase):
    def test_1143(self):
        f=load_solution(1143)().longestCommonSubsequence
        self.assertEqual(f("abcde","ace"),3)
        self.assertEqual(f("abc","def"),0)
        self.assertEqual(f("a"*1000,"a"*1000),1000)

    def test_1144(self):
        f=load_solution(1144)().movesToMakeZigzag
        self.assertEqual(f([1,2,3]),2)
        self.assertEqual(f([9,6,1,6,2]),4)
        self.assertEqual(f([1]),0)

    def test_1145(self):
        f=load_solution(1145)().btreeGameWinningMove
        root=TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)),TreeNode(3))
        self.assertTrue(f(root,5,3))
        self.assertFalse(f(TreeNode(1,TreeNode(2),TreeNode(3)),3,1))

    def test_1146(self):
        cls=load_solution(1146,"SnapshotArray");a=cls(3)
        a.set(0,5)
        self.assertEqual(a.snap(),0)
        a.set(0,6);a.set(0,9)
        self.assertEqual(a.get(0,0),5)
        self.assertEqual(a.snap(),1)
        self.assertEqual(a.get(0,1),9)
        self.assertEqual(a.get(2,1),0)

    def test_1147(self):
        f=load_solution(1147)().longestDecomposition
        self.assertEqual(f("ghiabcdefhelloadamhelloabcdefghi"),7)
        self.assertEqual(f("merchant"),1)
        self.assertEqual(f("antaprezatepzapreanta"),11)
        self.assertEqual(f("a"*1000),1000)

    def test_1154(self):
        f=load_solution(1154)().dayOfYear
        self.assertEqual(f("2019-01-09"),9)
        self.assertEqual(f("2019-02-10"),41)
        self.assertEqual(f("2000-12-31"),366)
        self.assertEqual(f("1900-12-31"),365)

    def test_1155(self):
        f=load_solution(1155)().numRollsToTarget
        self.assertEqual(f(1,6,3),1)
        self.assertEqual(f(2,6,7),6)
        self.assertEqual(f(30,30,500),222616187)
        for n,k in product(range(1,5),repeat=2):
            counts=Counter(map(sum,product(range(1,k+1),repeat=n)))
            for target in range(1,n*k+2):
                self.assertEqual(f(n,k,target),counts[target])

    def test_1156(self):
        f=load_solution(1156)().maxRepOpt1
        self.assertEqual(f("ababa"),3)
        self.assertEqual(f("aaabaaa"),6)
        self.assertEqual(f("aaaaa"),5)
        self.assertEqual(f("aaabbaaa"),4)

    def test_1157(self):
        cls=load_solution(1157,"MajorityChecker")
        a=cls([1,1,2,2,1,1])
        self.assertEqual(a.query(0,5,4),1)
        self.assertEqual(a.query(0,3,3),-1)
        self.assertEqual(a.query(2,3,2),2)
        rng=random.Random(1157)
        for _ in range(100):
            arr=[rng.randint(1,4) for _ in range(rng.randint(1,50))]
            checker=cls(arr)
            for _ in range(30):
                left=rng.randrange(len(arr));right=rng.randrange(left,len(arr))
                threshold=rng.randint((right-left+1)//2+1,right-left+1)
                expected=next((x for x,c in Counter(arr[left:right+1]).items() if c>=threshold),-1)
                self.assertEqual(checker.query(left,right,threshold),expected)

    def test_1160(self):
        f=load_solution(1160)().countCharacters
        self.assertEqual(f(["cat","bt","hat","tree"],"atach"),6)
        self.assertEqual(f(["hello","world","leetcode"],"welldonehoneyr"),10)
        self.assertEqual(f(["aaaa"],"aaa"),0)

    def test_exhaustive_swap(self):
        f=load_solution(1156)().maxRepOpt1
        from itertools import groupby
        def score(s):return max(sum(1 for _ in group) for _,group in groupby(s))
        for n in range(1,8):
            for raw in product("ab",repeat=n):
                arr=list(raw);best=score(arr)
                for i in range(n):
                    for j in range(i+1,n):
                        arr[i],arr[j]=arr[j],arr[i]
                        best=max(best,score(arr))
                        arr[i],arr[j]=arr[j],arr[i]
                self.assertEqual(f("".join(raw)),best)
