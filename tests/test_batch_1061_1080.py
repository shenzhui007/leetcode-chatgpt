import random
import unittest
from tests.helpers import load_solution,TreeNode,tree_values


class Batch1061To1080Tests(unittest.TestCase):
    def test_1061(self):
        f=load_solution(1061)().smallestEquivalentString
        self.assertEqual(f("parker","morris","parser"),"makkek")
        self.assertEqual(f("hello","world","hold"),"hdld")
        self.assertEqual(f("bc","ab","abc"),"aaa")

    def test_1071(self):
        f=load_solution(1071)().gcdOfStrings
        self.assertEqual(f("ABCABC","ABC"),"ABC")
        self.assertEqual(f("ABABAB","ABAB"),"AB")
        self.assertEqual(f("LEET","CODE"),"")

    def test_1072(self):
        f=load_solution(1072)().maxEqualRowsAfterFlips
        self.assertEqual(f([[0,1],[1,1]]),1)
        self.assertEqual(f([[0,1],[1,0]]),2)
        self.assertEqual(f([[0,0,0],[0,0,1],[1,1,0]]),2)
        self.assertEqual(f([[0],[1],[0]]),3)

    def test_1073(self):
        f=load_solution(1073)().addNegabinary
        self.assertEqual(f([1,1,1,1,1],[1,0,1]),[1,0,0,0,0])
        self.assertEqual(f([0],[0]),[0])
        self.assertEqual(f([1],[1]),[1,1,0])
        rng=random.Random(1073)
        def integer(bits):
            return sum(v*(-2)**i for i,v in enumerate(reversed(bits)))
        for _ in range(200):
            a=[1]+[rng.randrange(2) for _ in range(rng.randrange(15))]
            b=[1]+[rng.randrange(2) for _ in range(rng.randrange(15))]
            result=f(a,b)
            self.assertEqual(integer(result),integer(a)+integer(b))
            self.assertTrue(result==[0] or result[0]==1)

    def test_1074(self):
        f=load_solution(1074)().numSubmatrixSumTarget
        self.assertEqual(f([[0,1,0],[1,1,1],[0,1,0]],0),4)
        self.assertEqual(f([[1,-1],[-1,1]],0),5)
        self.assertEqual(f([[904]],0),0)
        self.assertEqual(f([[0]*100 for _ in range(100)],0),5050**2)

    def test_1078(self):
        f=load_solution(1078)().findOcurrences
        self.assertEqual(f("alice is a good girl she is a good student","a","good"),["girl","student"])
        self.assertEqual(f("we will we will rock you","we","will"),["we","rock"])
        self.assertEqual(f("one","one","one"),[])

    def test_1079(self):
        f=load_solution(1079)().numTilePossibilities
        self.assertEqual(f("AAB"),8)
        self.assertEqual(f("AAABBC"),188)
        self.assertEqual(f("V"),1)
        self.assertEqual(f("AAAAAAA"),7)
        self.assertEqual(f("ABCDEFG"),13699)

    def test_1080(self):
        f=load_solution(1080)().sufficientSubset
        root=TreeNode(1,TreeNode(2,TreeNode(-5)),TreeNode(-3,TreeNode(4)))
        self.assertEqual(tree_values(f(root,-1)),(1,None,(-3,(4,None,None),None)))
        self.assertIsNone(f(TreeNode(1,TreeNode(-1)),1))
        self.assertEqual(tree_values(f(TreeNode(2),2)),(2,None,None))
        root=TreeNode(1)
        for _ in range(4999):
            root=TreeNode(1,root)
        self.assertIsNone(f(root,5001))

    def test_randomized_submatrix(self):
        f=load_solution(1074)().numSubmatrixSumTarget
        rng=random.Random(1074)
        for _ in range(100):
            m,n=rng.randint(1,5),rng.randint(1,5)
            a=[[rng.randint(-2,2) for _ in range(n)] for _ in range(m)]
            target=rng.randint(-3,3)
            expected=sum(sum(a[i][j] for i in range(r1,r2+1) for j in range(c1,c2+1))==target
                         for r1 in range(m) for r2 in range(r1,m)
                         for c1 in range(n) for c2 in range(c1,n))
            self.assertEqual(f(a,target),expected)
