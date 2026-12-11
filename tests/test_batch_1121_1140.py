import random
import unittest
from functools import lru_cache
from tests.helpers import load_solution,TreeNode


class Batch1121To1140Tests(unittest.TestCase):
    def test_1122(self):
        f=load_solution(1122)().relativeSortArray
        self.assertEqual(f([2,3,1,3,2,4,6,7,9,2,19],[2,1,4,3,9,6]),[2,2,2,1,4,3,3,9,6,7,19])
        self.assertEqual(f([28,6,22,8,44,17],[22,28,8,6]),[22,28,8,6,17,44])

    def test_1123(self):
        f=load_solution(1123)().lcaDeepestLeaves
        node=TreeNode(2,TreeNode(7),TreeNode(4))
        root=TreeNode(3,TreeNode(5,TreeNode(6),node),TreeNode(1,TreeNode(0),TreeNode(8)))
        self.assertIs(f(root),node)
        single=TreeNode(1)
        self.assertIs(f(single),single)
        self.assertIs(f(TreeNode(0,TreeNode(1,None,single),TreeNode(3))),single)

    def test_1124(self):
        f=load_solution(1124)().longestWPI
        self.assertEqual(f([9,9,6,0,6,6,9]),3)
        self.assertEqual(f([6,6,6]),0)
        self.assertEqual(f([9]*10000),10000)

    def test_1125(self):
        f=load_solution(1125)().smallestSufficientTeam
        skills=["java","nodejs","reactjs"];people=[["java"],["nodejs"],["nodejs","reactjs"]]
        self.assertEqual(f(skills,people),[0,2])
        skills=["algorithms","math","java","reactjs","csharp","aws"]
        people=[["algorithms","math","java"],["algorithms","math","reactjs"],["java","csharp","aws"],["reactjs","csharp"],["csharp","math"],["aws","java"]]
        result=f(skills,people)
        self.assertEqual(len(result),2)
        self.assertEqual(set().union(*(set(people[i]) for i in result)),set(skills))

    def test_1128(self):
        f=load_solution(1128)().numEquivDominoPairs
        self.assertEqual(f([[1,2],[2,1],[3,4],[5,6]]),1)
        self.assertEqual(f([[1,2],[1,2],[1,1],[1,2],[2,2]]),3)
        self.assertEqual(f([[1,1]]*40000),40000*39999//2)

    def test_1129(self):
        f=load_solution(1129)().shortestAlternatingPaths
        self.assertEqual(f(3,[[0,1],[1,2]],[]),[0,1,-1])
        self.assertEqual(f(3,[[0,1]],[[1,2]]),[0,1,2])
        self.assertEqual(f(3,[[0,1],[1,1],[1,2]],[[1,1]]),[0,1,3])

    def test_1130(self):
        f=load_solution(1130)().mctFromLeafValues
        self.assertEqual(f([6,2,4]),32)
        self.assertEqual(f([4,11]),44)
        self.assertEqual(f([15]*40),39*225)

    def test_1131(self):
        f=load_solution(1131)().maxAbsValExpr
        self.assertEqual(f([1,2,3,4],[-1,4,5,6]),13)
        self.assertEqual(f([1,-2,-5,0,10],[0,-2,-1,-7,-4]),20)

    def test_1137(self):
        f=load_solution(1137)().tribonacci
        self.assertEqual([f(n) for n in range(5)],[0,1,1,2,4])
        self.assertEqual(f(25),1389537)
        self.assertEqual(f(37),2082876103)

    def test_1138(self):
        f=load_solution(1138)().alphabetBoardPath
        for target in ["leet","code","zvzazz","z","az","za"]:
            movement=f(target);x=y=0;result=[]
            for ch in movement:
                if ch=="!":
                    result.append(chr(97+x*5+y))
                else:
                    dx,dy={"U":(-1,0),"D":(1,0),"L":(0,-1),"R":(0,1)}[ch]
                    x+=dx;y+=dy
                    self.assertTrue(0<=x<6 and 0<=y<5 and x*5+y<=25)
            self.assertEqual("".join(result),target)

    def test_1139(self):
        f=load_solution(1139)().largest1BorderedSquare
        self.assertEqual(f([[1,1,1],[1,0,1],[1,1,1]]),9)
        self.assertEqual(f([[1,1,0,0]]),1)
        self.assertEqual(f([[0,0]]),0)
        self.assertEqual(f([[1]*100 for _ in range(100)]),10000)

    def test_1140(self):
        f=load_solution(1140)().stoneGameII
        self.assertEqual(f([2,7,9,4,4]),10)
        self.assertEqual(f([1,2,3,4,5,100]),104)
        self.assertEqual(f([7]),7)

    def test_randomized_intervals_and_abs(self):
        interval=load_solution(1124)().longestWPI
        absolute=load_solution(1131)().maxAbsValExpr
        rng=random.Random(1131)
        for _ in range(100):
            n=rng.randint(2,10);hours=[rng.randint(0,16) for _ in range(n)]
            self.assertEqual(interval(hours),max((j-i for i in range(n) for j in range(i+1,n+1) if sum(h>8 for h in hours[i:j])*2>j-i),default=0))
            a=[rng.randint(-10,10) for _ in range(n)];b=[rng.randint(-10,10) for _ in range(n)]
            self.assertEqual(absolute(a,b),max(abs(a[i]-a[j])+abs(b[i]-b[j])+abs(i-j) for i in range(n) for j in range(n)))

    def test_randomized_min_cost_tree(self):
        f=load_solution(1130)().mctFromLeafValues
        rng=random.Random(1130)
        for _ in range(100):
            arr=tuple(rng.randint(1,15) for _ in range(rng.randint(2,8)))
            @lru_cache(None)
            def brute(i,j):
                if i==j:return 0
                return min(brute(i,k)+brute(k+1,j)+max(arr[i:k+1])*max(arr[k+1:j+1]) for k in range(i,j))
            self.assertEqual(f(list(arr)),brute(0,len(arr)-1))
