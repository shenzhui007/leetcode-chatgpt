from collections import Counter
from itertools import permutations, product
from math import isqrt
import random
import unittest

from tests.helpers import TreeNode, load_solution, tree_values


class Batch901To920Tests(unittest.TestCase):
    def test_901(self):
        stock = load_solution(901,"StockSpanner")()
        self.assertEqual([stock.next(p) for p in [100,80,60,70,60,75,85]], [1,1,1,2,1,4,6])
        stock = load_solution(901,"StockSpanner")()
        self.assertEqual([stock.next(p) for p in range(1,1001)],list(range(1,1001)))

    def test_902(self):
        solve = load_solution(902)().atMostNGivenDigitSet
        self.assertEqual(solve(["1","3","5","7"],100),20)
        self.assertEqual(solve(["1","4","9"],10**9),29523)
        self.assertEqual(solve(["7"],8),1)
        self.assertEqual(solve(["9"],8),0)
        self.assertEqual(solve(["1","2"],12),4)

    def test_903(self):
        solve=load_solution(903)().numPermsDISequence
        self.assertEqual(solve("DID"),5)
        self.assertEqual(solve("D"),1)
        self.assertEqual(solve("I"*200),1)
        self.assertEqual(solve("D"*200),1)

    def test_904(self):
        solve=load_solution(904)().totalFruit
        self.assertEqual(solve([1,2,1]),3)
        self.assertEqual(solve([0,1,2,2]),3)
        self.assertEqual(solve([1,2,3,2,2]),4)
        self.assertEqual(solve([0]*100_000),100_000)

    def test_905(self):
        solve=load_solution(905)().sortArrayByParity
        for nums in ([3,1,2,4],[1],[0],[1,3,5],[2,4,6],[0,1,4,3,2,5]):
            result=solve(nums[:])
            self.assertCountEqual(result,nums)
            self.assertEqual([x%2 for x in result],sorted(x%2 for x in nums))

    def test_906(self):
        solve=load_solution(906)().superpalindromesInRange
        self.assertEqual(solve("4","1000"),4)
        self.assertEqual(solve("1","2"),1)
        self.assertEqual(solve("10","100"),0)
        self.assertEqual(solve("1",str(10**18-1)),70)

    def test_907(self):
        solve=load_solution(907)().sumSubarrayMins
        self.assertEqual(solve([3,1,2,4]),17)
        self.assertEqual(solve([11,81,94,43,3]),444)
        self.assertEqual(solve([2,2,2]),12)
        self.assertEqual(solve([30_000]*30_000), (30_000*30_000*30_001//2)%(10**9+7))

    def test_908(self):
        solve=load_solution(908)().smallestRangeI
        self.assertEqual(solve([1],0),0)
        self.assertEqual(solve([0,10],2),6)
        self.assertEqual(solve([1,3,6],3),0)

    def test_909(self):
        solve=load_solution(909)().snakesAndLadders
        board=[[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],
               [-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
        self.assertEqual(solve(board),4)
        self.assertEqual(solve([[-1,-1],[-1,3]]),1)
        self.assertEqual(solve([[-1]*3 for _ in range(3)]),2)

    def test_910(self):
        solve=load_solution(910)().smallestRangeII
        self.assertEqual(solve([1],0),0)
        self.assertEqual(solve([0,10],2),6)
        self.assertEqual(solve([1,3,6],3),3)
        self.assertEqual(solve([1,1,1],100),0)

    def test_911(self):
        cls=load_solution(911,"TopVotedCandidate")
        candidate=cls([0,1,1,0,0,1,0],[0,5,10,15,20,25,30])
        self.assertEqual([candidate.q(t) for t in [3,12,25,15,24,8]], [0,1,1,0,0,1])
        self.assertEqual(candidate.q(10**9),0)

    def test_912(self):
        solve=load_solution(912)().sortArray
        self.assertEqual(solve([5,2,3,1]),[1,2,3,5])
        self.assertEqual(solve([5,1,1,2,0,0]),[0,0,1,1,2,5])
        self.assertEqual(solve(list(range(50_000,0,-1))),list(range(1,50_001)))

    def test_913(self):
        solve=load_solution(913)().catMouseGame
        self.assertEqual(solve([[2,5],[3],[0,4,5],[1,4,5],[2,3],[0,2,3]]),0)
        self.assertEqual(solve([[1,3],[0],[3],[0,2]]),1)
        self.assertEqual(solve([[2],[2],[0,1]]),2)

    def test_914(self):
        solve=load_solution(914)().hasGroupsSizeX
        self.assertTrue(solve([1,2,3,4,4,3,2,1]))
        self.assertFalse(solve([1,1,1,2,2,2,3,3]))
        self.assertFalse(solve([0]))
        self.assertTrue(solve([0]*6+[1]*9))

    def test_915(self):
        solve=load_solution(915)().partitionDisjoint
        self.assertEqual(solve([5,0,3,8,6]),3)
        self.assertEqual(solve([1,1,1,0,6,12]),4)
        self.assertEqual(solve([1,2]),1)
        self.assertEqual(solve([0,0]),1)

    def test_916(self):
        solve=load_solution(916)().wordSubsets
        words=["amazon","apple","facebook","google","leetcode"]
        self.assertEqual(solve(words,["e","o"]),["facebook","google","leetcode"])
        self.assertEqual(solve(words,["lc","eo"]),["leetcode"])
        self.assertEqual(solve(["acaac","cccbb","aacbb","caacc","bcbbb"],["c","cc","b"]),["cccbb"])

    def test_917(self):
        solve=load_solution(917)().reverseOnlyLetters
        self.assertEqual(solve("ab-cd"),"dc-ba")
        self.assertEqual(solve("a-bC-dEf-ghIj"),"j-Ih-gfE-dCba")
        self.assertEqual(solve("Test1ng-Leet=code-Q!"),"Qedo1ct-eeLg=ntse-T!")
        self.assertEqual(solve("123"),"123")

    def test_918(self):
        solve=load_solution(918)().maxSubarraySumCircular
        self.assertEqual(solve([1,-2,3,-2]),3)
        self.assertEqual(solve([5,-3,5]),10)
        self.assertEqual(solve([-3,-2,-3]),-2)
        self.assertEqual(solve([0]),0)

    def test_919(self):
        cls=load_solution(919,"CBTInserter")
        root=TreeNode(1,TreeNode(2))
        inserter=cls(root)
        self.assertEqual(inserter.insert(3),1)
        self.assertEqual(inserter.insert(4),2)
        self.assertEqual(inserter.insert(5),2)
        self.assertIs(inserter.get_root(),root)
        self.assertEqual(tree_values(root),(1,(2,(4,None,None),(5,None,None)),(3,None,None)))

    def test_920(self):
        solve=load_solution(920)().numMusicPlaylists
        self.assertEqual(solve(3,3,1),6)
        self.assertEqual(solve(2,3,0),6)
        self.assertEqual(solve(2,3,1),2)
        self.assertEqual(solve(1,100,0),1)


class Differential901To920Tests(unittest.TestCase):
    def test_901_against_direct_span(self):
        rng=random.Random(901)
        stock=load_solution(901,"StockSpanner")()
        prices=[]
        for _ in range(1000):
            price=rng.randint(1,20)
            span=1
            for old in reversed(prices):
                if old>price: break
                span+=1
            self.assertEqual(stock.next(price),span)
            prices.append(price)

    def test_902_against_enumeration(self):
        rng=random.Random(902)
        solve=load_solution(902)().atMostNGivenDigitSet
        for _ in range(150):
            digits=sorted(rng.sample("123456789",rng.randint(1,9)))
            n=rng.randint(1,1000)
            expected=sum(set(str(x))<=set(digits) for x in range(1,n+1))
            self.assertEqual(solve(digits,n),expected)

    def test_903_against_every_permutation(self):
        solve=load_solution(903)().numPermsDISequence
        for n in range(1,6):
            counts=Counter("".join("I" if a<b else "D" for a,b in zip(p,p[1:]))
                           for p in permutations(range(n+1)))
            for s in product("ID",repeat=n):
                self.assertEqual(solve("".join(s)),counts["".join(s)])

    def test_907_against_all_subarrays(self):
        rng=random.Random(907)
        solve=load_solution(907)().sumSubarrayMins
        for _ in range(150):
            arr=[rng.randint(1,8) for _ in range(rng.randint(1,20))]
            self.assertEqual(solve(arr),sum(min(arr[i:j]) for i in range(len(arr)) for j in range(i+1,len(arr)+1)))

    def test_910_against_all_sign_assignments(self):
        rng=random.Random(910)
        solve=load_solution(910)().smallestRangeII
        for _ in range(150):
            nums=[rng.randint(0,20) for _ in range(rng.randint(1,8))]
            k=rng.randint(0,10)
            expected=min(max(a+b*k for a,b in zip(nums,signs))-min(a+b*k for a,b in zip(nums,signs))
                         for signs in product((-1,1),repeat=len(nums)))
            self.assertEqual(solve(nums,k),expected)

    def test_912_against_sorted(self):
        rng=random.Random(912)
        solve=load_solution(912)().sortArray
        for _ in range(200):
            arr=[rng.randint(-100,100) for _ in range(rng.randint(1,100))]
            self.assertEqual(solve(arr),sorted(arr))

    def test_913_against_game_state_value_iteration(self):
        rng=random.Random(913)
        solve=load_solution(913)().catMouseGame
        for _ in range(100):
            n=rng.randint(3,7)
            graph=[[] for _ in range(n)]
            for a in range(n):
                for b in range(a+1,n):
                    if rng.random()<0.45:
                        graph[a].append(b);graph[b].append(a)
            if any(not graph[i] for i in range(n)) or any(not any(v for v in graph[i]) for i in range(1,n)):
                continue
            states={(m,c,t):(1 if m==0 else 2 if m==c else 0)
                    for m in range(n) for c in range(1,n) for t in (0,1)}
            while True:
                nxt=states.copy()
                for (m,c,t),v in states.items():
                    if v:continue
                    children=[states[x,c,1] for x in graph[m]] if t==0 else [states[m,x,0] for x in graph[c] if x]
                    player=t+1
                    if player in children:nxt[m,c,t]=player
                    elif all(ch==3-player for ch in children):nxt[m,c,t]=3-player
                if nxt==states:break
                states=nxt
            self.assertEqual(solve(graph),states[1,2,0],graph)

    def test_918_against_every_circular_subarray(self):
        rng=random.Random(918)
        solve=load_solution(918)().maxSubarraySumCircular
        for _ in range(200):
            nums=[rng.randint(-10,10) for _ in range(rng.randint(1,12))]
            expected=max(sum(nums[(i+d)%len(nums)] for d in range(k))
                         for i in range(len(nums)) for k in range(1,len(nums)+1))
            self.assertEqual(solve(nums),expected)

    def test_920_against_explicit_playlists(self):
        solve=load_solution(920)().numMusicPlaylists
        for n in range(1,4):
            for goal in range(n,7):
                for k in range(n):
                    expected=sum(len(set(seq))==n and all(seq[i] not in seq[max(0,i-k):i] for i in range(goal))
                                 for seq in product(range(n),repeat=goal))
                    self.assertEqual(solve(n,goal,k),expected)


if __name__=="__main__":
    unittest.main()
