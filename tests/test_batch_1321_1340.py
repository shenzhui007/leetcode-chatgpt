import random
import unittest
from tests.helpers import load_solution,TreeNode,tree_values


class Batch1321To1340Tests(unittest.TestCase):
    def test_1323(self):
        f=load_solution(1323)().maximum69Number
        self.assertEqual([f(n) for n in [9669,9996,9999]],[9969,9999,9999])

    def test_1324(self):
        f=load_solution(1324)().printVertically
        self.assertEqual(f("HOW ARE YOU"),["HAY","ORO","WEU"])
        self.assertEqual(f("TO BE OR NOT TO BE"),["TBONTB","OEROOE","   T"])

    def test_1325(self):
        f=load_solution(1325)().removeLeafNodes
        root=TreeNode(1,TreeNode(2,TreeNode(2)),TreeNode(3,TreeNode(2),TreeNode(4)))
        self.assertEqual(tree_values(f(root,2)),(1,None,(3,None,(4,None,None))))
        self.assertIsNone(f(TreeNode(2,TreeNode(2)),2))

    def test_1326(self):
        f=load_solution(1326)().minTaps
        self.assertEqual(f(5,[3,4,1,1,0,0]),1)
        self.assertEqual(f(3,[0,0,0,0]),-1)
        self.assertEqual(f(1,[0,1]),1)
        rng=random.Random(1326)
        for _ in range(100):
            n=rng.randint(1,7);ranges=[rng.randint(0,3) for _ in range(n+1)]
            best=n+2
            for mask in range(1,1<<(n+1)):
                if mask.bit_count()>=best:continue
                intervals=sorted((max(0,i-ranges[i]),min(n,i+ranges[i])) for i in range(n+1) if mask>>i&1)
                right=0
                for a,b in intervals:
                    if a>right:break
                    right=max(right,b)
                if right==n:best=mask.bit_count()
            self.assertEqual(f(n,ranges),-1 if best==n+2 else best)

    def test_1328(self):
        f=load_solution(1328)().breakPalindrome
        self.assertEqual(f("abccba"),"aaccba")
        self.assertEqual(f("a"),"")
        self.assertEqual(f("aba"),"abb")

    def test_1329(self):
        f=load_solution(1329)().diagonalSort
        self.assertEqual(f([[3,3,1,1],[2,2,1,2],[1,1,1,2]]),[[1,1,1,1],[1,2,2,2],[1,2,3,3]])

    def test_1330(self):
        f=load_solution(1330)().maxValueAfterReverse
        self.assertEqual(f([2,3,1,5,4]),10)
        self.assertEqual(f([2,4,9,24,2,1,10]),68)
        rng=random.Random(1330)
        for _ in range(200):
            a=[rng.randint(-10,10) for _ in range(rng.randint(2,10))]
            def value(x):return sum(abs(b-c) for b,c in zip(x,x[1:]))
            expected=max(value(a[:i]+a[i:j][::-1]+a[j:]) for i in range(len(a)) for j in range(i+1,len(a)+1))
            self.assertEqual(f(a),expected)

    def test_1331(self):
        f=load_solution(1331)().arrayRankTransform
        self.assertEqual(f([40,10,20,30]),[4,1,2,3])
        self.assertEqual(f([100]*3),[1]*3)
        self.assertEqual(f([]),[])

    def test_1332(self):
        f=load_solution(1332)().removePalindromeSub
        self.assertEqual(f("ababa"),1)
        self.assertEqual(f("abb"),2)

    def test_1333(self):
        f=load_solution(1333)().filterRestaurants
        data=[[1,4,1,40,10],[2,8,0,50,5],[3,8,1,30,4],[4,10,0,10,3],[5,1,1,15,1]]
        self.assertEqual(f(data,1,50,10),[3,1,5])
        self.assertEqual(f(data,0,50,10),[4,3,2,1,5])

    def test_1334(self):
        f=load_solution(1334)().findTheCity
        self.assertEqual(f(4,[[0,1,3],[1,2,1],[1,3,4],[2,3,1]],4),3)
        self.assertEqual(f(5,[[0,1,2],[0,4,8],[1,2,3],[1,4,2],[2,3,1],[3,4,1]],2),0)

    def test_1335(self):
        f=load_solution(1335)().minDifficulty
        self.assertEqual(f([6,5,4,3,2,1],2),7)
        self.assertEqual(f([9,9,9],4),-1)
        self.assertEqual(f([1,1,1],3),3)

    def test_1337(self):
        f=load_solution(1337)().kWeakestRows
        self.assertEqual(f([[1,1,0,0,0],[1,1,1,1,0],[1,0,0,0,0],[1,1,0,0,0],[1,1,1,1,1]],3),[2,0,3])

    def test_1338(self):
        f=load_solution(1338)().minSetSize
        self.assertEqual(f([3,3,3,3,5,5,5,2,2,7]),2)
        self.assertEqual(f([7]*6),1)

    def test_1339(self):
        f=load_solution(1339)().maxProduct
        root=TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)),TreeNode(3,TreeNode(6)))
        self.assertEqual(f(root),110)

    def test_1340(self):
        f=load_solution(1340)().maxJumps
        self.assertEqual(f([6,4,14,6,8,13,9,7,10,6,12],2),4)
        self.assertEqual(f([3]*5,3),1)
        self.assertEqual(f([7,6,5,4,3,2,1],1),7)
