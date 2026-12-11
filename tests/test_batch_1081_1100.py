import random
import unittest
from itertools import product
from tests.helpers import load_solution


class MountainArray:
    def __init__(self, data):
        self.data=data
        self.calls=0

    def get(self, i):
        self.calls+=1
        if self.calls>100:
            raise AssertionError("Exceeded get call limit")
        return self.data[i]

    def length(self):
        return len(self.data)


class Batch1081To1100Tests(unittest.TestCase):
    def test_1081(self):
        f=load_solution(1081)().smallestSubsequence
        self.assertEqual(f("bcabc"),"abc")
        self.assertEqual(f("cbacdcbc"),"acdb")
        self.assertEqual(f("aaaa"),"a")

    def test_1089(self):
        f=load_solution(1089)().duplicateZeros
        for n in range(1,9):
            for inp in product(range(2),repeat=n):
                arr=list(inp)
                expected=[x for value in inp for x in ([0,0] if value==0 else [value])][:n]
                self.assertIsNone(f(arr))
                self.assertEqual(arr,expected)

    def test_1090(self):
        f=load_solution(1090)().largestValsFromLabels
        self.assertEqual(f([5,4,3,2,1],[1,1,2,2,3],3,1),9)
        self.assertEqual(f([5,4,3,2,1],[1,3,3,3,2],3,2),12)
        self.assertEqual(f([5,4,3,2],[1,1,1,1],4,2),9)

    def test_1091(self):
        f=load_solution(1091)().shortestPathBinaryMatrix
        self.assertEqual(f([[0,1],[1,0]]),2)
        self.assertEqual(f([[0,0,0],[1,1,0],[1,1,0]]),4)
        self.assertEqual(f([[1]]),-1)
        self.assertEqual(f([[0]]),1)
        self.assertEqual(f([[0]*100 for _ in range(100)]),100)

    def test_1092(self):
        f=load_solution(1092)().shortestCommonSupersequence
        def subseq(s,t):
            iterator=iter(t)
            return all(c in iterator for c in s)
        def min_length(a,b):
            if not a or not b:
                return len(a)+len(b)
            if a[0]==b[0]:
                return 1+min_length(a[1:],b[1:])
            return 1+min(min_length(a[1:],b),min_length(a,b[1:]))
        for a,b in [("abac","cab"),("aaaaaaaa","aaaaaaaa"),("ab","ba"),("abc","def"),("abab","aaba")]:
            result=f(a,b)
            self.assertTrue(subseq(a,result) and subseq(b,result))
            self.assertEqual(len(result),min_length(a,b))
        self.assertEqual(len(f("a"*1000,"b"*1000)),2000)

    def test_1093(self):
        f=load_solution(1093)().sampleStats
        self.assertEqual(f([0,1,3,4]+[0]*252),[1,3,2.375,2.5,3])
        self.assertEqual(f([10**9]+[0]*255),[0,0,0,0,0])
        self.assertEqual(f([0]*255+[7]),[255,255,255,255,255])

    def test_1094(self):
        f=load_solution(1094)().carPooling
        self.assertFalse(f([[2,1,5],[3,3,7]],4))
        self.assertTrue(f([[2,1,5],[3,3,7]],5))
        self.assertTrue(f([[2,0,5],[3,5,1000]],3))

    def test_1095(self):
        f=load_solution(1095)().findInMountainArray
        self.assertEqual(f(3,MountainArray([1,2,3,4,5,3,1])),2)
        self.assertEqual(f(3,MountainArray([0,1,2,4,2,1])),-1)
        data=list(range(5001))+list(range(4999,0,-1))
        for target in [0,1,5000,4999,5001]:
            arr=MountainArray(data)
            self.assertEqual(f(target,arr),data.index(target) if target in data else -1)
            self.assertLessEqual(arr.calls,100)

    def test_1096(self):
        f=load_solution(1096)().braceExpansionII
        self.assertEqual(f("{a,b}{c,{d,e}}"),["ac","ad","ae","bc","bd","be"])
        self.assertEqual(f("{{a,z},a{b,c},{ab,z}}"),["a","ab","ac","z"])
        self.assertEqual(f("abc"),["abc"])
        self.assertEqual(f("{a,a}{b,c}"),["ab","ac"])
