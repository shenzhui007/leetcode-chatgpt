import random
import unittest
from itertools import combinations
from tests.helpers import load_solution, TreeNode, tree_values


class Batch1021To1040Tests(unittest.TestCase):
    def test_1021(self):
        f = load_solution(1021)().removeOuterParentheses
        self.assertEqual(f("(()())(())"), "()()()")
        self.assertEqual(f("()()"), "")
        self.assertEqual(f("("*50000+")"*50000), "("*49999+")"*49999)

    def test_1022(self):
        f = load_solution(1022)().sumRootToLeaf
        self.assertEqual(f(TreeNode(1,TreeNode(0,TreeNode(0),TreeNode(1)),TreeNode(1,TreeNode(0),TreeNode(1)))), 22)
        self.assertEqual(f(TreeNode(0)), 0)

    def test_1023(self):
        f = load_solution(1023)().camelMatch
        q = ["FooBar","FooBarTest","FootBall","FrameBuffer","ForceFeedBack"]
        self.assertEqual(f(q,"FB"), [True,False,True,True,False])
        self.assertEqual(f(q,"FoBa"), [True,False,True,False,False])

    def test_1024(self):
        f = load_solution(1024)().videoStitching
        self.assertEqual(f([[0,2],[4,6],[8,10],[1,9],[1,5],[5,9]],10), 3)
        self.assertEqual(f([[0,1],[1,2]],5), -1)
        self.assertEqual(f([[0,100]],100), 1)

    def test_1025(self):
        f = load_solution(1025)().divisorGame
        self.assertFalse(f(1))
        self.assertTrue(f(2))
        self.assertFalse(f(3))
        self.assertTrue(f(1000))

    def test_1026(self):
        f = load_solution(1026)().maxAncestorDiff
        root = TreeNode(8,TreeNode(3,TreeNode(1),TreeNode(6,TreeNode(4),TreeNode(7))),TreeNode(10,None,TreeNode(14,TreeNode(13))))
        self.assertEqual(f(root), 7)
        self.assertEqual(f(TreeNode(0,TreeNode(100000))),100000)

    def test_1027(self):
        f = load_solution(1027)().longestArithSeqLength
        self.assertEqual(f([3,6,9,12]), 4)
        self.assertEqual(f([9,4,7,2,10]), 3)
        self.assertEqual(f([20,1,15,3,10,5,8]), 4)
        self.assertEqual(f([5]*100),100)

    def test_1028(self):
        f = load_solution(1028)().recoverFromPreorder
        self.assertEqual(tree_values(f("1-2--3--4-5--6--7")),(1,(2,(3,None,None),(4,None,None)),(5,(6,None,None),(7,None,None))))
        self.assertEqual(tree_values(f("1-401--349---90--88")),(1,(401,(349,(90,None,None),None),(88,None,None)),None))

    def test_1029(self):
        f = load_solution(1029)().twoCitySchedCost
        self.assertEqual(f([[10,20],[30,200],[400,50],[30,20]]),110)
        self.assertEqual(f([[259,770],[448,54],[926,667],[184,139],[840,118],[577,469]]),1859)

    def test_1030(self):
        f = load_solution(1030)().allCellsDistOrder
        result = f(3,4,2,1)
        self.assertEqual(set(map(tuple,result)), {(r,c) for r in range(3) for c in range(4)})
        dist = [abs(r-2)+abs(c-1) for r,c in result]
        self.assertEqual(dist,sorted(dist))
        self.assertEqual(f(1,1,0,0),[[0,0]])

    def test_1031(self):
        f = load_solution(1031)().maxSumTwoNoOverlap
        self.assertEqual(f([0,6,5,2,2,5,1,9,4],1,2),20)
        self.assertEqual(f([3,8,1,3,2,1,8,9,0],3,2),29)
        self.assertEqual(f([2,1,5,6,0,9,5,0,3,8],4,3),31)

    def test_1032(self):
        f = load_solution(1032,"StreamChecker")(["cd","f","kl"])
        self.assertEqual([f.query(ch) for ch in "abcdefghijkl"], [False,False,False,True,False,True,False,False,False,False,False,True])
        f = load_solution(1032,"StreamChecker")(["a","aaa","ba"])
        self.assertEqual([f.query(ch) for ch in "baaab"], [False,True,True,True,False])

    def test_1033(self):
        f = load_solution(1033)().numMovesStones
        self.assertEqual(f(1,2,5),[1,2])
        self.assertEqual(f(4,3,2),[0,0])
        self.assertEqual(f(1,4,7),[2,4])

    def test_1034(self):
        f = load_solution(1034)().colorBorder
        self.assertEqual(f([[1,1],[1,2]],0,0,3),[[3,3],[3,2]])
        self.assertEqual(f([[1,1,1],[1,1,1],[1,1,1]],1,1,2),[[2,2,2],[2,1,2],[2,2,2]])
        self.assertEqual(f([[1,2,2],[2,3,2]],0,1,3),[[1,3,3],[2,3,3]])

    def test_1035(self):
        f = load_solution(1035)().maxUncrossedLines
        self.assertEqual(f([1,4,2],[1,2,4]),2)
        self.assertEqual(f([2,5,1,2,5],[10,5,2,1,5,2]),3)
        self.assertEqual(f([1],[2]),0)

    def test_1036(self):
        f = load_solution(1036)().isEscapePossible
        self.assertFalse(f([[0,1],[1,0]],[0,0],[0,2]))
        self.assertFalse(f([[0,1],[1,0]],[0,2],[0,0]))
        self.assertTrue(f([],[0,0],[999999,999999]))
        self.assertTrue(f([[0,1]],[0,0],[0,2]))
        self.assertTrue(f([[1,0],[0,2],[1,1]],[0,0],[0,1]))

    def test_1037(self):
        f = load_solution(1037)().isBoomerang
        self.assertTrue(f([[1,1],[2,3],[3,2]]))
        self.assertFalse(f([[1,1],[2,2],[3,3]]))
        self.assertFalse(f([[1,1],[1,1],[2,3]]))

    def test_1038(self):
        f = load_solution(1038)().bstToGst
        self.assertEqual(tree_values(f(TreeNode(2,TreeNode(1),TreeNode(3)))),(5,(6,None,None),(3,None,None)))

    def test_1039(self):
        f = load_solution(1039)().minScoreTriangulation
        self.assertEqual(f([1,2,3]),6)
        self.assertEqual(f([3,7,4,5]),144)
        self.assertEqual(f([1,3,1,4,1,5]),13)

    def test_1040(self):
        f = load_solution(1040)().numMovesStonesII
        self.assertEqual(f([7,4,9]),[1,2])
        self.assertEqual(f([6,5,4,3,10]),[2,3])
        self.assertEqual(f([1,2,3,4]),[0,0])
        self.assertEqual(f([1,2,3,10]),[2,6])

    def test_randomized_two_windows(self):
        f = load_solution(1031)().maxSumTwoNoOverlap
        rng = random.Random(1031)
        for _ in range(150):
            nums = [rng.randrange(10) for _ in range(rng.randint(2,10))]
            a = rng.randint(1,len(nums)-1)
            b = rng.randint(1,len(nums)-a)
            expected = max(sum(nums[i:i+a])+sum(nums[j:j+b])
                           for i in range(len(nums)-a+1)
                           for j in range(len(nums)-b+1) if i+a<=j or j+b<=i)
            self.assertEqual(f(nums,a,b),expected)

    def test_random_arithmetic(self):
        f = load_solution(1027)().longestArithSeqLength
        rng = random.Random(1027)
        for _ in range(100):
            nums = [rng.randrange(8) for _ in range(rng.randrange(2,10))]
            expected = 2
            for length in range(3,len(nums)+1):
                if any(len(set(b-a for a,b in zip(seq,seq[1:])))==1 for seq in combinations(nums,length)):
                    expected = length
            self.assertEqual(f(nums),expected)
