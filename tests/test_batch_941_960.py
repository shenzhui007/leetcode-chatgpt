from collections import deque
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd
import random
import unittest

from tests.helpers import TreeNode, load_solution


class Batch941To960Tests(unittest.TestCase):
    def test_941(self):
        solve=load_solution(941)().validMountainArray
        self.assertTrue(solve([0,3,2,1]))
        for arr in ([2,1],[3,5,5],[1,2,3],[3,2,1],[1],[0,1,0,1]):
            self.assertFalse(solve(arr))

    def test_942(self):
        solve=load_solution(942)().diStringMatch
        for text in ("IDID","III","DDI","I","D","ID"*50000):
            result=solve(text)
            self.assertEqual(sorted(result),list(range(len(text)+1)))
            self.assertTrue(all((a<b)==(c=="I") for a,b,c in zip(result,result[1:],text)))

    def test_943(self):
        solve=load_solution(943)().shortestSuperstring
        for words,length in [(["alex","loves","leetcode"],17),(["catg","ctaagt","gcta","ttca","atgcatc"],16),(["a"],1)]:
            result=solve(words)
            self.assertTrue(all(w in result for w in words))
            self.assertEqual(len(result),length)

    def test_944(self):
        solve=load_solution(944)().minDeletionSize
        self.assertEqual(solve(["cba","daf","ghi"]),1)
        self.assertEqual(solve(["a","b"]),0)
        self.assertEqual(solve(["zyx","wvu","tsr"]),3)

    def test_945(self):
        solve=load_solution(945)().minIncrementForUnique
        self.assertEqual(solve([1,2,2]),1)
        self.assertEqual(solve([3,2,1,2,1,7]),6)
        self.assertEqual(solve([0]*100_000),100_000*99_999//2)

    def test_946(self):
        solve=load_solution(946)().validateStackSequences
        self.assertTrue(solve([1,2,3,4,5],[4,5,3,2,1]))
        self.assertFalse(solve([1,2,3,4,5],[4,3,5,1,2]))
        self.assertTrue(solve([1],[1]))

    def test_947(self):
        solve=load_solution(947)().removeStones
        self.assertEqual(solve([[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]),5)
        self.assertEqual(solve([[0,0],[0,2],[1,1],[2,0],[2,2]]),3)
        self.assertEqual(solve([[0,0]]),0)
        self.assertEqual(solve([[i,i] for i in range(1000)]),0)

    def test_948(self):
        solve=load_solution(948)().bagOfTokensScore
        self.assertEqual(solve([100],50),0)
        self.assertEqual(solve([200,100],150),1)
        self.assertEqual(solve([100,200,300,400],200),2)
        self.assertEqual(solve([],100),0)

    def test_949(self):
        solve=load_solution(949)().largestTimeFromDigits
        self.assertEqual(solve([1,2,3,4]),"23:41")
        self.assertEqual(solve([5,5,5,5]),"")
        self.assertEqual(solve([0,0,0,0]),"00:00")
        self.assertEqual(solve([2,3,5,9]),"23:59")

    def test_950(self):
        solve=load_solution(950)().deckRevealedIncreasing
        self.assertEqual(solve([17,13,11,2,3,5,7]),[2,13,3,11,5,17,7])
        for deck in ([1,1000],[5],[2,4,3,1]):
            cards=deque(solve(deck))
            revealed=[]
            while cards:
                revealed.append(cards.popleft())
                if cards:cards.append(cards.popleft())
            self.assertEqual(revealed,sorted(deck))

    def test_951(self):
        solve=load_solution(951)().flipEquiv
        x=TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)),TreeNode(3))
        y=TreeNode(1,TreeNode(3),TreeNode(2,TreeNode(5),TreeNode(4)))
        self.assertTrue(solve(x,y))
        self.assertTrue(solve(None,None))
        self.assertFalse(solve(None,x))
        self.assertFalse(solve(x,TreeNode(1,TreeNode(2),TreeNode(3))))

    def test_952(self):
        solve=load_solution(952)().largestComponentSize
        self.assertEqual(solve([4,6,15,35]),4)
        self.assertEqual(solve([20,50,9,63]),2)
        self.assertEqual(solve([2,3,6,7,4,12,21,39]),8)
        self.assertEqual(solve([1,2,3,5]),1)

    def test_953(self):
        solve=load_solution(953)().isAlienSorted
        self.assertTrue(solve(["hello","leetcode"],"hlabcdefgijkmnopqrstuvwxyz"))
        self.assertFalse(solve(["word","world","row"],"worldabcefghijkmnpqstuvxyz"))
        self.assertFalse(solve(["apple","app"],"abcdefghijklmnopqrstuvwxyz"))

    def test_954(self):
        solve=load_solution(954)().canReorderDoubled
        self.assertFalse(solve([3,1,3,6]))
        self.assertFalse(solve([2,1,2,6]))
        self.assertTrue(solve([4,-2,2,-4]))
        self.assertTrue(solve([0,0]))
        self.assertFalse(solve([0,1]))

    def test_955(self):
        solve=load_solution(955)().minDeletionSize
        self.assertEqual(solve(["ca","bb","ac"]),1)
        self.assertEqual(solve(["xc","yb","za"]),0)
        self.assertEqual(solve(["zyx","wvu","tsr"]),3)
        self.assertEqual(solve(["edcba"]),0)

    def test_956(self):
        solve=load_solution(956)().tallestBillboard
        self.assertEqual(solve([1,2,3,6]),6)
        self.assertEqual(solve([1,2,3,4,5,6]),10)
        self.assertEqual(solve([1,2]),0)
        self.assertEqual(solve([250]*20),2500)

    def test_957(self):
        solve=load_solution(957)().prisonAfterNDays
        self.assertEqual(solve([0,1,0,1,1,0,0,1],7),[0,0,1,1,0,0,0,0])
        self.assertEqual(solve([1,0,0,1,0,0,1,0],10**9),[0,0,1,1,1,1,1,0])
        self.assertEqual(solve([0]*8,1),[0,1,1,1,1,1,1,0])

    def test_958(self):
        solve=load_solution(958)().isCompleteTree
        self.assertTrue(solve(TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)),TreeNode(3,TreeNode(6)))))
        self.assertFalse(solve(TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)),TreeNode(3,None,TreeNode(7)))))
        self.assertFalse(solve(TreeNode(1,None,TreeNode(2))))
        self.assertTrue(solve(TreeNode(1)))

    def test_959(self):
        solve=load_solution(959)().regionsBySlashes
        self.assertEqual(solve([" /","/ "]),2)
        self.assertEqual(solve([" /","  "]),1)
        self.assertEqual(solve(["/\\","\\/"]),5)
        self.assertEqual(solve([" "]),1)
        self.assertEqual(solve(["/"]),2)

    def test_960(self):
        solve=load_solution(960)().minDeletionSize
        self.assertEqual(solve(["babca","bbazb"]),3)
        self.assertEqual(solve(["edcba"]),4)
        self.assertEqual(solve(["ghi","def","abc"]),0)


class Differential941To960Tests(unittest.TestCase):
    def test_943_against_word_permutations(self):
        solve=load_solution(943)().shortestSuperstring
        rng=random.Random(943)
        pool=["".join(p) for p in product("abc",repeat=3)]
        def overlap(a,b):
            return max([0]+[k for k in range(1,min(len(a),len(b))+1) if a[-k:]==b[:k]])
        for _ in range(60):
            words=rng.sample(pool,rng.randint(1,6))
            length=min(sum(map(len,p))-sum(overlap(a,b) for a,b in zip(p,p[1:])) for p in permutations(words))
            result=solve(words)
            self.assertTrue(all(w in result for w in words))
            self.assertEqual(len(result),length)

    def test_948_against_all_token_actions(self):
        solve=load_solution(948)().bagOfTokensScore
        rng=random.Random(948)
        for _ in range(80):
            tokens=[rng.randrange(1,11) for _ in range(rng.randint(0,7))]
            @lru_cache(None)
            def brute(mask,power,score):
                best=score
                for i,t in enumerate(tokens):
                    if mask&(1<<i):continue
                    if power>=t:best=max(best,brute(mask|1<<i,power-t,score+1))
                    if score:best=max(best,brute(mask|1<<i,power+t,score-1))
                return best
            power=rng.randrange(16)
            self.assertEqual(solve(tokens,power),brute(0,power,0))

    def test_952_against_gcd_graph(self):
        solve=load_solution(952)().largestComponentSize
        rng=random.Random(952)
        for _ in range(150):
            nums=rng.sample(range(1,100),rng.randint(1,15))
            seen=set();best=0
            for i in range(len(nums)):
                if i in seen:continue
                stack=[i];seen.add(i);size=0
                while stack:
                    u=stack.pop();size+=1
                    for v in range(len(nums)):
                        if v not in seen and gcd(nums[u],nums[v])>1:
                            seen.add(v);stack.append(v)
                best=max(best,size)
            self.assertEqual(solve(nums),best)

    def test_954_against_pair_search(self):
        solve=load_solution(954)().canReorderDoubled
        rng=random.Random(954)
        def brute(a):
            if not a:return True
            return any((a[j]==2*a[0] or a[0]==2*a[j]) and brute(a[1:j]+a[j+1:])
                       for j in range(1,len(a)))
        for _ in range(150):
            a=[rng.randint(-5,5) for _ in range(2*rng.randint(1,4))]
            self.assertEqual(solve(a),brute(a))

    def test_955_and_960_against_all_column_subsets(self):
        rng=random.Random(955)
        two=load_solution(955)().minDeletionSize
        three=load_solution(960)().minDeletionSize
        for _ in range(140):
            n,m=rng.randint(1,5),rng.randint(1,7)
            rows=["".join(rng.choices("abc",k=m)) for _ in range(n)]
            best2=best3=m
            for mask in product((0,1),repeat=m):
                kept=["".join(c for c,flag in zip(row,mask) if flag) for row in rows]
                deleted=m-sum(mask)
                if kept==sorted(kept):best2=min(best2,deleted)
                if all(list(w)==sorted(w) for w in kept):best3=min(best3,deleted)
            self.assertEqual(two(rows),best2)
            self.assertEqual(three(rows),best3)

    def test_956_against_assignments(self):
        solve=load_solution(956)().tallestBillboard
        rng=random.Random(956)
        for _ in range(80):
            rods=[rng.randint(1,12) for _ in range(rng.randint(1,8))]
            expected=0
            for labels in product((0,1,2),repeat=len(rods)):
                a=sum(x for x,l in zip(rods,labels) if l==1)
                b=sum(x for x,l in zip(rods,labels) if l==2)
                if a==b:expected=max(expected,a)
            self.assertEqual(solve(rods),expected)

    def test_957_against_direct_simulation(self):
        solve=load_solution(957)().prisonAfterNDays
        rng=random.Random(957)
        for _ in range(100):
            state=[rng.randrange(2) for _ in range(8)]
            n=rng.randint(1,200)
            ans=state[:]
            for _ in range(n):ans=[0]+[int(ans[i-1]==ans[i+1]) for i in range(1,7)]+[0]
            self.assertEqual(solve(state,n),ans)


if __name__=="__main__":
    unittest.main()
