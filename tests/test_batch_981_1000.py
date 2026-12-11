from collections import deque
from functools import lru_cache
from itertools import permutations, product
from math import isqrt
import random
import unittest

from tests.helpers import TreeNode, load_solution, tree_values


class Batch981To1000Tests(unittest.TestCase):
    def test_981(self):
        tm=load_solution(981,"TimeMap")()
        tm.set("foo","bar",1)
        self.assertEqual(tm.get("foo",1),"bar")
        self.assertEqual(tm.get("foo",3),"bar")
        tm.set("foo","bar2",4)
        self.assertEqual(tm.get("foo",4),"bar2")
        self.assertEqual(tm.get("foo",5),"bar2")
        self.assertEqual(tm.get("foo",0),"")
        self.assertEqual(tm.get("unknown",100),"")

    def test_982(self):
        solve=load_solution(982)().countTriplets
        self.assertEqual(solve([2,1,3]),12)
        self.assertEqual(solve([0,0,0]),27)
        self.assertEqual(solve([65535]*1000),0)
        self.assertEqual(solve([0]*1000),10**9)

    def test_983(self):
        solve=load_solution(983)().mincostTickets
        self.assertEqual(solve([1,4,6,7,8,20],[2,7,15]),11)
        self.assertEqual(solve([1,2,3,4,5,6,7,8,9,10,30,31],[2,7,15]),17)
        self.assertEqual(solve([365],[100,1,20]),1)

    def test_984(self):
        solve=load_solution(984)().strWithout3a3b
        for a,b in [(1,2),(4,1),(0,2),(2,0),(100,100),(5,2),(2,5)]:
            result=solve(a,b)
            self.assertEqual(result.count("a"),a)
            self.assertEqual(result.count("b"),b)
            self.assertNotIn("aaa",result);self.assertNotIn("bbb",result)

    def test_985(self):
        solve=load_solution(985)().sumEvenAfterQueries
        self.assertEqual(solve([1,2,3,4],[[1,0],[-3,1],[-4,0],[2,3]]),[8,6,2,4])
        self.assertEqual(solve([1],[[4,0]]),[0])
        self.assertEqual(solve([-2],[[1,0],[-1,0]]),[0,-2])

    def test_986(self):
        solve=load_solution(986)().intervalIntersection
        self.assertEqual(solve([[0,2],[5,10],[13,23],[24,25]],[[1,5],[8,12],[15,24],[25,26]]),
                         [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]])
        self.assertEqual(solve([[1,3],[5,9]],[]),[])
        self.assertEqual(solve([[0,3]],[[1,2]]),[[1,2]])

    def test_987(self):
        solve=load_solution(987)().verticalTraversal
        self.assertEqual(solve(TreeNode(3,TreeNode(9),TreeNode(20,TreeNode(15),TreeNode(7)))),
                         [[9],[3,15],[20],[7]])
        root=TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(6)),TreeNode(3,TreeNode(5),TreeNode(7)))
        self.assertEqual(solve(root),[[4],[2],[1,5,6],[3],[7]])

    def test_988(self):
        solve=load_solution(988)().smallestFromLeaf
        root=TreeNode(0,TreeNode(1,TreeNode(3),TreeNode(4)),TreeNode(2,TreeNode(3),TreeNode(4)))
        self.assertEqual(solve(root),"dba")
        self.assertEqual(solve(TreeNode(25,TreeNode(1,TreeNode(1),TreeNode(3)),TreeNode(3,TreeNode(0),TreeNode(2)))),"adz")
        self.assertEqual(solve(TreeNode(0)),"a")
        root=TreeNode(0)
        for _ in range(8499):root=TreeNode(0,root)
        self.assertEqual(solve(root),"a"*8500)

    def test_989(self):
        solve=load_solution(989)().addToArrayForm
        self.assertEqual(solve([1,2,0,0],34),[1,2,3,4])
        self.assertEqual(solve([2,7,4],181),[4,5,5])
        self.assertEqual(solve([2,1,5],806),[1,0,2,1])
        self.assertEqual(solve([9]*10_000,1),[1]+[0]*10_000)

    def test_990(self):
        solve=load_solution(990)().equationsPossible
        self.assertFalse(solve(["a==b","b!=a"]))
        self.assertTrue(solve(["b==a","a==b"]))
        self.assertFalse(solve(["a==b","b==c","a!=c"]))
        self.assertFalse(solve(["a!=a"]))

    def test_991(self):
        solve=load_solution(991)().brokenCalc
        self.assertEqual(solve(2,3),2)
        self.assertEqual(solve(5,8),2)
        self.assertEqual(solve(3,10),3)
        self.assertEqual(solve(100,1),99)

    def test_992(self):
        solve=load_solution(992)().subarraysWithKDistinct
        self.assertEqual(solve([1,2,1,2,3],2),7)
        self.assertEqual(solve([1,2,1,3,4],3),3)
        self.assertEqual(solve([1]*20_000,1),20_000*20_001//2)

    def test_993(self):
        solve=load_solution(993)().isCousins
        self.assertFalse(solve(TreeNode(1,TreeNode(2,TreeNode(4)),TreeNode(3)),4,3))
        self.assertTrue(solve(TreeNode(1,TreeNode(2,None,TreeNode(4)),TreeNode(3,None,TreeNode(5))),5,4))
        self.assertFalse(solve(TreeNode(1,TreeNode(2),TreeNode(3)),2,3))

    def test_994(self):
        solve=load_solution(994)().orangesRotting
        self.assertEqual(solve([[2,1,1],[1,1,0],[0,1,1]]),4)
        self.assertEqual(solve([[2,1,1],[0,1,1],[1,0,1]]),-1)
        self.assertEqual(solve([[0,2]]),0)
        self.assertEqual(solve([[1]]),-1)

    def test_995(self):
        solve=load_solution(995)().minKBitFlips
        self.assertEqual(solve([0,1,0],1),2)
        self.assertEqual(solve([1,1,0],2),-1)
        self.assertEqual(solve([0,0,0,1,0,1,1,0],3),3)
        self.assertEqual(solve([0]*100_000,100_000),1)

    def test_996(self):
        solve=load_solution(996)().numSquarefulPerms
        self.assertEqual(solve([1,17,8]),2)
        self.assertEqual(solve([2,2,2]),1)
        self.assertEqual(solve([1]),1)
        self.assertEqual(solve([0]*12),1)

    def test_997(self):
        solve=load_solution(997)().findJudge
        self.assertEqual(solve(2,[[1,2]]),2)
        self.assertEqual(solve(3,[[1,3],[2,3]]),3)
        self.assertEqual(solve(3,[[1,3],[2,3],[3,1]]),-1)
        self.assertEqual(solve(1,[]),1)

    def test_998(self):
        solve=load_solution(998)().insertIntoMaxTree
        root=TreeNode(4,TreeNode(1),TreeNode(3,TreeNode(2)))
        self.assertEqual(tree_values(solve(root,5)),(5,(4,(1,None,None),(3,(2,None,None),None)),None))
        root=TreeNode(5,TreeNode(2),TreeNode(3,TreeNode(1)))
        self.assertEqual(tree_values(solve(root,4)),(5,(2,None,None),(4,(3,(1,None,None),None),None)))

    def test_999(self):
        solve=load_solution(999)().numRookCaptures
        board=[["."]*8 for _ in range(8)]
        board[3][3]="R"
        for r,c in [(0,3),(3,0),(3,7),(7,3)]:board[r][c]="p"
        self.assertEqual(solve(board),4)
        board[1][3]="B";board[3][1]="B"
        self.assertEqual(solve(board),2)

    def test_1000(self):
        solve=load_solution(1000)().mergeStones
        self.assertEqual(solve([3,2,4,1],2),20)
        self.assertEqual(solve([3,2,4,1],3),-1)
        self.assertEqual(solve([3,5,1,2,6],3),25)
        self.assertEqual(solve([1],30),0)


class Differential981To1000Tests(unittest.TestCase):
    def test_982_against_all_ordered_triples(self):
        solve=load_solution(982)().countTriplets
        rng=random.Random(982)
        for _ in range(100):
            nums=[rng.randrange(32) for _ in range(rng.randint(1,14))]
            self.assertEqual(solve(nums),sum((a&b&c)==0 for a,b,c in product(nums,repeat=3)))

    def test_983_against_calendar_dp(self):
        solve=load_solution(983)().mincostTickets
        rng=random.Random(983)
        for _ in range(150):
            days=sorted(rng.sample(range(1,100),rng.randint(1,25)));cost=[rng.randint(1,40) for _ in range(3)]
            active=set(days);dp=[0]*100
            for day in range(1,100):
                dp[day]=min(dp[max(0,day-d)]+c for d,c in zip((1,7,30),cost)) if day in active else dp[day-1]
            self.assertEqual(solve(days,cost),dp[99])

    def test_984_all_feasible_counts(self):
        solve=load_solution(984)().strWithout3a3b
        for a in range(101):
            for b in range(101):
                if max(a,b)>2*(min(a,b)+1):continue
                text=solve(a,b)
                self.assertEqual((text.count("a"),text.count("b")),(a,b))
                self.assertNotIn("aaa",text);self.assertNotIn("bbb",text)

    def test_992_against_all_subarrays(self):
        solve=load_solution(992)().subarraysWithKDistinct
        rng=random.Random(992)
        for _ in range(150):
            nums=[rng.randint(1,6) for _ in range(rng.randint(1,20))];k=rng.randint(1,6)
            self.assertEqual(solve(nums,k),sum(len(set(nums[i:j]))==k for i in range(len(nums)) for j in range(i+1,len(nums)+1)))

    def test_995_against_state_bfs(self):
        solve=load_solution(995)().minKBitFlips
        for n in range(1,8):
            for k in range(1,n+1):
                goal=(1<<n)-1;dist={goal:0};queue=deque([goal])
                while queue:
                    state=queue.popleft()
                    for i in range(n-k+1):
                        nxt=state^(((1<<k)-1)<<i)
                        if nxt not in dist:dist[nxt]=dist[state]+1;queue.append(nxt)
                for state in range(1<<n):
                    self.assertEqual(solve([(state>>i)&1 for i in range(n)],k),dist.get(state,-1))

    def test_996_against_unique_permutations(self):
        solve=load_solution(996)().numSquarefulPerms
        rng=random.Random(996)
        for _ in range(60):
            nums=rng.choices([0,1,2,3,7,8,9,16,17],k=rng.randint(1,7))
            expected=sum(all(isqrt(a+b)**2==a+b for a,b in zip(p,p[1:])) for p in set(permutations(nums)))
            self.assertEqual(solve(nums),expected)

    def test_1000_against_explicit_merges(self):
        solve=load_solution(1000)().mergeStones
        rng=random.Random(1000)
        for _ in range(100):
            stones=tuple(rng.randint(1,10) for _ in range(rng.randint(1,8)));k=rng.randint(2,5)
            @lru_cache(None)
            def brute(a):
                if len(a)==1:return 0
                best=float("inf")
                for i in range(len(a)-k+1):
                    total=sum(a[i:i+k]);next_=a[:i]+(total,)+a[i+k:]
                    best=min(best,total+brute(next_))
                return best
            expected=brute(stones)
            self.assertEqual(solve(list(stones),k),expected if expected!=float("inf") else -1)


if __name__=="__main__":
    unittest.main()
