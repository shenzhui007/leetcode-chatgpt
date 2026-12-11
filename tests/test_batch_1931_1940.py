import random
import unittest
from tests.helpers import load_solution, TreeNode, tree_values


class Batch1931To1940Tests(unittest.TestCase):
    def test_1931(self):
        solve=load_solution(1931)().colorTheGrid
        self.assertEqual(solve(1,1),3)
        self.assertEqual(solve(1,2),6)
        self.assertEqual(solve(5,5),580986)
    def test_1932(self):
        solve=load_solution(1932)().canMerge
        root=solve([TreeNode(2,TreeNode(1)),TreeNode(3,TreeNode(2),TreeNode(5)),TreeNode(5,TreeNode(4))])
        self.assertEqual(tree_values(root),(3,(2,(1,None,None),None),(5,(4,None,None),None)))
        self.assertIsNone(solve([TreeNode(5,TreeNode(3),TreeNode(8)),TreeNode(3,TreeNode(2),TreeNode(6))]))
    def test_1935(self):
        solve=load_solution(1935)().canBeTypedWords
        self.assertEqual(solve('hello world','ad'),1)
        self.assertEqual(solve('leet code','lt'),1)
    def test_1936(self):
        solve=load_solution(1936)().addRungs
        self.assertEqual(solve([1,3,5,10],2),2)
        self.assertEqual(solve([3,6,8,10],3),0)
    def test_1937(self):
        solve=load_solution(1937)().maxPoints
        self.assertEqual(solve([[1,2,3],[1,5,1],[3,1,1]]),9)
        self.assertEqual(solve([[1,5],[2,3],[4,2]]),11)
    def test_1938(self):
        solve=load_solution(1938)().maxGeneticDifference
        self.assertEqual(solve([-1,0,1,1],[[0,2],[3,2],[2,5]]),[2,3,7])
        parents=[-1,0,0,1,1,2,3,3,6]
        rng=random.Random(1938)
        queries=[[rng.randrange(len(parents)),rng.randrange(128)] for _ in range(50)]
        expected=[]
        for node,value in queries:
            best=0
            while node!=-1:
                best=max(best,node^value)
                node=parents[node]
            expected.append(best)
        self.assertEqual(solve(parents,queries),expected)
