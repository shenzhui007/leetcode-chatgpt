import unittest
from tests.helpers import load_solution, linked_list, TreeNode
from itertools import combinations

class Batch1361To1370Tests(unittest.TestCase):
    def test_1361(self):
        f=load_solution(1361)().validateBinaryTreeNodes
        self.assertTrue(f(4,[1,-1,3,-1],[2,-1,-1,-1]))
        self.assertFalse(f(4,[1,-1,3,-1],[2,3,-1,-1]))
        self.assertFalse(f(4,[1,0,3,-1],[-1,-1,-1,-1]))
    def test_1362(self):
        f=load_solution(1362)().closestDivisors
        for n in range(1,100):
            a,b=f(n)
            self.assertIn(a*b,(n+1,n+2))
            self.assertEqual(abs(a-b),min(t//x-x for t in (n+1,n+2) for x in range(1,int(t**0.5)+1) if t%x==0))
    def test_1363(self):
        f=load_solution(1363)().largestMultipleOfThree
        self.assertEqual(f([8,1,9]),'981')
        self.assertEqual(f([8,6,7,1,0]),'8760')
        self.assertEqual(f([0,0,0]),'0')
        self.assertEqual(f([1]),'')
        for a in ([2,2,2,4,7],[1,2,3,4,5],[0,0,1,2]):
            candidates=[int(''.join(map(str,sorted(c,reverse=True)))) for k in range(1,len(a)+1) for c in combinations(a,k) if sum(c)%3==0]
            self.assertEqual(f(a),str(max(candidates)) if candidates else '')
    def test_1365(self):
        f=load_solution(1365)().smallerNumbersThanCurrent
        self.assertEqual(f([8,1,2,2,3]),[4,0,1,1,3])
        self.assertEqual(f([7,7,7]),[0,0,0])
    def test_1366(self):
        f=load_solution(1366)().rankTeams
        self.assertEqual(f(['ABC','ACB','ABC','ACB','ACB']),'ACB')
        self.assertEqual(f(['WXYZ','XYZW']),'XWYZ')
        self.assertEqual(f(['ZMNAGUEDSJYLBOPHRQICWFXTVK']),'ZMNAGUEDSJYLBOPHRQICWFXTVK')
    def test_1367(self):
        f=load_solution(1367)().isSubPath
        root=TreeNode(1,TreeNode(1,TreeNode(1,TreeNode(2))),TreeNode(4))
        self.assertTrue(f(linked_list([1,1,2]),root))
        self.assertFalse(f(linked_list([1,2,2]),root))
        self.assertTrue(f(linked_list([4]),root))
    def test_1368(self):
        f=load_solution(1368)().minCost
        self.assertEqual(f([[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]]),3)
        self.assertEqual(f([[1,1,3],[3,2,2],[1,1,4]]),0)
        self.assertEqual(f([[4]]),0)
    def test_1370(self):
        f=load_solution(1370)().sortString
        self.assertEqual(f('aaaabbbbcccc'),'abccbaabccba')
        self.assertEqual(f('rat'),'art')
        self.assertEqual(f('aaa'),'aaa')
