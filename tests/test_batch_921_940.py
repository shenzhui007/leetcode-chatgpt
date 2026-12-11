from collections import deque
from itertools import combinations, product
import random
import unittest

from tests.helpers import TreeNode, load_solution


def valid_three_parts(arr, cuts):
    i,j=cuts
    if not (0<=i<j-1<len(arr)-1):
        return False
    parts=[arr[:i+1],arr[i+1:j],arr[j:]]
    return len({int("".join(map(str,p)),2) for p in parts})==1


def apply_stamps(stamp,target,order):
    out=["?"]*len(target)
    for i in order:
        if not 0<=i<=len(target)-len(stamp):
            return False
        out[i:i+len(stamp)]=stamp
    return "".join(out)==target


class Batch921To940Tests(unittest.TestCase):
    def test_921(self):
        solve=load_solution(921)().minAddToMakeValid
        self.assertEqual(solve("())"),1)
        self.assertEqual(solve("((("),3)
        self.assertEqual(solve("))(("),4)
        self.assertEqual(solve("()()"),0)

    def test_922(self):
        solve=load_solution(922)().sortArrayByParityII
        for nums in ([4,2,5,7],[2,3],[1,3,2,4],[1,0]):
            result=solve(nums[:])
            self.assertCountEqual(result,nums)
            self.assertTrue(all(i%2==a%2 for i,a in enumerate(result)))

    def test_923(self):
        solve=load_solution(923)().threeSumMulti
        self.assertEqual(solve([1,1,2,2,3,3,4,4,5,5],8),20)
        self.assertEqual(solve([1,1,2,2,2,2],5),12)
        self.assertEqual(solve([0]*3000,0),(3000*2999*2998//6)%(10**9+7))

    def test_924(self):
        solve=load_solution(924)().minMalwareSpread
        self.assertEqual(solve([[1,1,0],[1,1,0],[0,0,1]],[0,1]),0)
        self.assertEqual(solve([[1,0,0],[0,1,0],[0,0,1]],[0,2]),0)
        self.assertEqual(solve([[1,1,1],[1,1,1],[1,1,1]],[1,2]),1)

    def test_925(self):
        solve=load_solution(925)().isLongPressedName
        self.assertTrue(solve("alex","aaleex"))
        self.assertFalse(solve("saeed","ssaaedd"))
        self.assertTrue(solve("a","aaaa"))
        self.assertFalse(solve("a","ab"))
        self.assertFalse(solve("aa","a"))

    def test_926(self):
        solve=load_solution(926)().minFlipsMonoIncr
        self.assertEqual(solve("00110"),1)
        self.assertEqual(solve("010110"),2)
        self.assertEqual(solve("00011000"),2)
        self.assertEqual(solve("0"*50_000+"1"*50_000),0)

    def test_927(self):
        solve=load_solution(927)().threeEqualParts
        self.assertTrue(valid_three_parts([1,0,1,0,1],solve([1,0,1,0,1])))
        self.assertEqual(solve([1,1,0,1,1]),[-1,-1])
        self.assertTrue(valid_three_parts([1,1,0,0,1],solve([1,1,0,0,1])))
        self.assertTrue(valid_three_parts([0,0,0],solve([0,0,0])))

    def test_928(self):
        solve=load_solution(928)().minMalwareSpread
        self.assertEqual(solve([[1,1,0],[1,1,0],[0,0,1]],[0,1]),0)
        self.assertEqual(solve([[1,1,0],[1,1,1],[0,1,1]],[0,1]),1)
        self.assertEqual(solve([[1,1,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,1]],[0,1]),1)

    def test_929(self):
        solve=load_solution(929)().numUniqueEmails
        self.assertEqual(solve(["test.email+alex@example.com","test.e.mail+bob@example.com","testemail@example.org"]),2)
        self.assertEqual(solve(["a@x.com","b@x.com","c@x.com"]),3)
        self.assertEqual(solve(["a@a.b.com","a@ab.com"]),2)

    def test_930(self):
        solve=load_solution(930)().numSubarraysWithSum
        self.assertEqual(solve([1,0,1,0,1],2),4)
        self.assertEqual(solve([0]*5,0),15)
        self.assertEqual(solve([0]*30_000,0),30_000*30_001//2)
        self.assertEqual(solve([1,1],0),0)

    def test_931(self):
        solve=load_solution(931)().minFallingPathSum
        self.assertEqual(solve([[2,1,3],[6,5,4],[7,8,9]]),13)
        self.assertEqual(solve([[-19,57],[-40,-5]]),-59)
        self.assertEqual(solve([[7]]),7)

    def test_932(self):
        solve=load_solution(932)().beautifulArray
        for n in [1,2,4,5,20,1000]:
            order=solve(n)
            self.assertEqual(sorted(order),list(range(1,n+1)))
            at={x:i for i,x in enumerate(order)}
            for a,b in combinations(order,2):
                if (a+b)%2==0:
                    self.assertFalse(at[a]<at[(a+b)//2]<at[b])

    def test_933(self):
        cls=load_solution(933,"RecentCounter")
        counter=cls()
        self.assertEqual([counter.ping(t) for t in [1,100,3001,3002]],[1,2,3,3])

    def test_934(self):
        solve=load_solution(934)().shortestBridge
        self.assertEqual(solve([[0,1],[1,0]]),1)
        self.assertEqual(solve([[0,1,0],[0,0,0],[0,0,1]]),2)
        self.assertEqual(solve([[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]]),1)

    def test_935(self):
        solve=load_solution(935)().knightDialer
        self.assertEqual(solve(1),10)
        self.assertEqual(solve(2),20)
        self.assertEqual(solve(3131),136006598)
        self.assertEqual(solve(3),46)

    def test_936(self):
        solve=load_solution(936)().movesToStamp
        for stamp,target in [("abc","ababc"),("abca","aabcaca"),("a","aaaa"),("ab","ab")]:
            result=solve(stamp,target)
            self.assertLessEqual(len(result),10*len(target))
            self.assertTrue(apply_stamps(stamp,target,result))
        self.assertEqual(solve("abc","abd"),[])

    def test_937(self):
        solve=load_solution(937)().reorderLogFiles
        logs=["dig1 8 1 5 1","let1 art can","dig2 3 6","let2 own kit dig","let3 art zero"]
        self.assertEqual(solve(logs),[logs[i] for i in [1,4,3,0,2]])
        self.assertEqual(solve(["b aa","a aa","d 9","c 0"]),["a aa","b aa","d 9","c 0"])

    def test_938(self):
        solve=load_solution(938)().rangeSumBST
        root=TreeNode(10,TreeNode(5,TreeNode(3),TreeNode(7)),TreeNode(15,None,TreeNode(18)))
        self.assertEqual(solve(root,7,15),32)
        self.assertEqual(solve(root,10,10),10)

    def test_939(self):
        solve=load_solution(939)().minAreaRect
        self.assertEqual(solve([[1,1],[1,3],[3,1],[3,3],[2,2]]),4)
        self.assertEqual(solve([[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]]),2)
        self.assertEqual(solve([[0,0],[1,1],[2,2]]),0)

    def test_940(self):
        solve=load_solution(940)().distinctSubseqII
        self.assertEqual(solve("abc"),7)
        self.assertEqual(solve("aba"),6)
        self.assertEqual(solve("aaa"),3)
        self.assertEqual(solve("a"*2000),2000)


class Differential921To940Tests(unittest.TestCase):
    def test_923_against_triples(self):
        solve=load_solution(923)().threeSumMulti
        rng=random.Random(923)
        for _ in range(150):
            arr=[rng.randrange(8) for _ in range(rng.randint(3,16))]
            goal=rng.randrange(24)
            self.assertEqual(solve(arr,goal),sum(sum(triple)==goal for triple in combinations(arr,3)))

    def test_924_928_against_toy_graph_spread(self):
        rng=random.Random(924)
        solvers=[load_solution(i)().minMalwareSpread for i in (924,928)]
        for _ in range(150):
            n=rng.randint(2,9)
            graph=[[int(i==j) for j in range(n)] for i in range(n)]
            for i,j in combinations(range(n),2):
                graph[i][j]=graph[j][i]=rng.randrange(2)
            initial=rng.sample(range(n),rng.randrange(1,n))
            for remove_node,solve in zip((False,True),solvers):
                def infected(removed):
                    seen=set(initial)-{removed};queue=deque(seen)
                    while queue:
                        u=queue.popleft()
                        for v,edge in enumerate(graph[u]):
                            if edge and v not in seen and not (remove_node and v==removed):
                                seen.add(v);queue.append(v)
                    return len(seen)
                expected=min(initial,key=lambda x:(infected(x),x))
                self.assertEqual(solve(graph,initial),expected,(graph,initial,remove_node))

    def test_926_against_cut_points(self):
        solve=load_solution(926)().minFlipsMonoIncr
        rng=random.Random(926)
        for _ in range(200):
            s="".join(rng.choices("01",k=rng.randint(1,20)))
            self.assertEqual(solve(s),min(s[:i].count("1")+s[i:].count("0") for i in range(len(s)+1)))

    def test_927_against_all_cuts(self):
        solve=load_solution(927)().threeEqualParts
        for n in range(3,9):
            for bits in product((0,1),repeat=n):
                arr=list(bits)
                possible=any(valid_three_parts(arr,(i,j)) for i in range(n) for j in range(i+2,n))
                result=solve(arr)
                self.assertEqual(result!=[-1,-1],possible)
                if possible:self.assertTrue(valid_three_parts(arr,result))

    def test_930_against_all_subarrays(self):
        solve=load_solution(930)().numSubarraysWithSum
        rng=random.Random(930)
        for _ in range(150):
            nums=[rng.randrange(2) for _ in range(rng.randint(1,20))]
            goal=rng.randrange(len(nums)+1)
            self.assertEqual(solve(nums,goal),sum(sum(nums[i:j])==goal for i in range(len(nums)) for j in range(i+1,len(nums)+1)))

    def test_936_against_explicit_short_stamping(self):
        solve=load_solution(936)().movesToStamp
        for stamp in ("ab","aa","aba"):
            for n in range(len(stamp),6):
                seen={"?"*n};queue=deque(seen)
                while queue:
                    s=queue.popleft()
                    for i in range(n-len(stamp)+1):
                        t=s[:i]+stamp+s[i+len(stamp):]
                        if t not in seen:seen.add(t);queue.append(t)
                for chars in product("ab",repeat=n):
                    target="".join(chars);order=solve(stamp,target)
                    self.assertEqual(bool(order),target in seen)
                    if order:self.assertTrue(apply_stamps(stamp,target,order))

    def test_939_against_diagonals(self):
        solve=load_solution(939)().minAreaRect
        rng=random.Random(939)
        for _ in range(120):
            pts=rng.sample(list(product(range(5),repeat=2)),rng.randint(1,20))
            pool=set(pts)
            expected=min((abs((x1-x2)*(y1-y2)) for (x1,y1),(x2,y2) in combinations(pts,2)
                          if x1!=x2 and y1!=y2 and (x1,y2) in pool and (x2,y1) in pool),default=0)
            self.assertEqual(solve([list(p) for p in pts]),expected)

    def test_940_against_explicit_subsequences(self):
        solve=load_solution(940)().distinctSubseqII
        rng=random.Random(940)
        for _ in range(150):
            s="".join(rng.choices("abc",k=rng.randint(1,10)))
            expected=len({"".join(t) for k in range(1,len(s)+1) for t in combinations(s,k)})
            self.assertEqual(solve(s),expected)


if __name__=="__main__":
    unittest.main()
