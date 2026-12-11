import unittest
from tests.helpers import load_solution, TreeNode
from collections import Counter

class Batch1371To1380Tests(unittest.TestCase):
    def test_1371(self):
        f=load_solution(1371)().findTheLongestSubstring
        self.assertEqual(f('eleetminicoworoep'),13)
        self.assertEqual(f('leetcodeisgreat'),5)
        self.assertEqual(f('bcbcbc'),6)
    def test_1372(self):
        f=load_solution(1372)().longestZigZag
        root=TreeNode(1,None,TreeNode(2,TreeNode(3,None,TreeNode(4))))
        self.assertEqual(f(root),3)
        self.assertEqual(f(TreeNode(1)),0)
    def test_1373(self):
        f=load_solution(1373)().maxSumBST
        self.assertEqual(f(TreeNode(4,TreeNode(3,TreeNode(1),TreeNode(2)))),2)
        self.assertEqual(f(TreeNode(5,TreeNode(2),TreeNode(7))),14)
        self.assertEqual(f(TreeNode(-4,TreeNode(-2),TreeNode(-5))),0)
    def test_1374(self):
        f=load_solution(1374)().generateTheString
        for n in range(1,50):
            s=f(n)
            self.assertEqual(len(s),n)
            self.assertTrue(all(x%2 for x in Counter(s).values()))
    def test_1375(self):
        f=load_solution(1375)().numTimesAllBlue
        self.assertEqual(f([3,2,4,1,5]),2)
        self.assertEqual(f([1,2,3,4]),4)
    def test_1376(self):
        f=load_solution(1376)().numOfMinutes
        self.assertEqual(f(6,2,[2,2,-1,2,2,2],[0,0,1,0,0,0]),1)
        self.assertEqual(f(1,0,[-1],[0]),0)
        self.assertEqual(f(4,0,[-1,0,1,2],[2,3,4,0]),9)
    def test_1377(self):
        f=load_solution(1377)().frogPosition
        edges=[[1,2],[1,3],[1,7],[2,4],[2,6],[3,5]]
        self.assertAlmostEqual(f(7,edges,2,4),1/6)
        self.assertAlmostEqual(f(7,edges,1,7),1/3)
        self.assertEqual(f(7,edges,2,2),0)
        self.assertEqual(f(1,[],100,1),1)
    def test_1379(self):
        f=load_solution(1379)().getTargetCopy
        a=TreeNode(1,TreeNode(2),TreeNode(2))
        b=TreeNode(1,TreeNode(2),TreeNode(2))
        self.assertIs(f(a,b,a.right),b.right)
    def test_1380(self):
        f=load_solution(1380)().luckyNumbers
        self.assertEqual(f([[3,7,8],[9,11,13],[15,16,17]]),[15])
        self.assertEqual(f([[3,1],[2,4]]),[])
