import unittest
from tests.helpers import load_solution, TreeNode
from itertools import combinations

class Batch1381To1390Tests(unittest.TestCase):
    def test_1381(self):
        h=load_solution(1381,'CustomStack')(3)
        h.push(1);h.push(2);h.push(3);h.push(4);h.increment(2,100);h.increment(5,10)
        self.assertEqual([h.pop() for _ in range(4)],[13,112,111,-1])
    def test_1382(self):
        f=load_solution(1382)().balanceBST
        root=TreeNode(1);cur=root
        for i in range(2,100):
            cur.right=TreeNode(i);cur=cur.right
        def check(n):
            if n is None:return [],0
            a,x=check(n.left);b,y=check(n.right)
            self.assertLessEqual(abs(x-y),1)
            return a+[n.val]+b,1+max(x,y)
        self.assertEqual(check(f(root))[0],list(range(1,100)))
    def test_1383(self):
        f=load_solution(1383)().maxPerformance
        s=[2,10,3,1,5,8];e=[5,4,3,9,7,2]
        for k in range(1,7):
            expected=max(sum(s[i] for i in p)*min(e[i] for i in p) for j in range(1,k+1) for p in combinations(range(6),j))
            self.assertEqual(f(6,s,e,k),expected)
    def test_1385(self):
        f=load_solution(1385)().findTheDistanceValue
        self.assertEqual(f([4,5,8],[10,9,1,8],2),2)
        self.assertEqual(f([1,2,3],[1,2],0),1)
    def test_1386(self):
        f=load_solution(1386)().maxNumberOfFamilies
        self.assertEqual(f(3,[[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]]),4)
        self.assertEqual(f(2,[[1,10],[2,1]]),4)
        self.assertEqual(f(3,[[1,5],[1,6],[2,2],[2,9]]),3)
    def test_1387(self):
        f=load_solution(1387)().getKth
        self.assertEqual(f(12,15,2),13)
        self.assertEqual(f(1,1,1),1)
    def test_1388(self):
        f=load_solution(1388)().maxSizeSlices
        for a in ([1,2,3,4,5,6],[8,9,8,6,1,1],[4,1,2,5,8,3,1,9,7]):
            n=len(a)
            expected=max(sum(a[i] for i in p) for p in combinations(range(n),n//3) if all((i+1)%n not in p for i in p))
            self.assertEqual(f(a),expected)
    def test_1389(self):
        f=load_solution(1389)().createTargetArray
        self.assertEqual(f([0,1,2,3,4],[0,1,2,2,1]),[0,4,1,3,2])
    def test_1390(self):
        f=load_solution(1390)().sumFourDivisors
        self.assertEqual(f([21,4,7]),32)
        self.assertEqual(f([8,27]),55)
        self.assertEqual(f([1,2,3,4,5,9,16]),0)
