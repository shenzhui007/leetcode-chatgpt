import heapq
from itertools import combinations, product
import random
import unittest

from tests.helpers import TreeNode, load_solution


class Batch961To980Tests(unittest.TestCase):
    def test_961(self):
        solve=load_solution(961)().repeatedNTimes
        self.assertEqual(solve([1,2,3,3]),3)
        self.assertEqual(solve([2,1,2,5,3,2]),2)
        self.assertEqual(solve([5,1,5,2,5,3,5,4]),5)

    def test_962(self):
        solve=load_solution(962)().maxWidthRamp
        self.assertEqual(solve([6,0,8,2,1,5]),4)
        self.assertEqual(solve([9,8,1,0,1,9,4,0,4,1]),7)
        self.assertEqual(solve([3,2,1]),0)
        self.assertEqual(solve([0]*50_000),49_999)

    def test_963(self):
        solve=load_solution(963)().minAreaFreeRect
        self.assertAlmostEqual(solve([[1,2],[2,1],[1,0],[0,1]]),2)
        self.assertAlmostEqual(solve([[0,1],[2,1],[1,1],[1,0],[2,0]]),1)
        self.assertEqual(solve([[0,3],[1,2],[3,1],[1,3],[2,1]]),0)

    def test_964(self):
        solve=load_solution(964)().leastOpsExpressTarget
        self.assertEqual(solve(3,19),5)
        self.assertEqual(solve(5,501),8)
        self.assertEqual(solve(100,100_000_000),3)
        self.assertEqual(solve(3,1),1)
        self.assertEqual(solve(2,2),0)

    def test_965(self):
        solve=load_solution(965)().isUnivalTree
        self.assertTrue(solve(TreeNode(1,TreeNode(1),TreeNode(1))))
        self.assertFalse(solve(TreeNode(2,TreeNode(2,TreeNode(5)),TreeNode(2))))
        self.assertTrue(solve(TreeNode(0)))

    def test_966(self):
        solve=load_solution(966)().spellchecker
        self.assertEqual(solve(["KiTe","kite","hare","Hare"],["kite","Kite","KiTe","Hare","HARE","Hear","hear","keti","keet","keto"]),
                         ["kite","KiTe","KiTe","Hare","hare","","","KiTe","","KiTe"])
        self.assertEqual(solve(["yellow"],["YellOw"]),["yellow"])

    def test_967(self):
        solve=load_solution(967)().numsSameConsecDiff
        self.assertCountEqual(solve(3,7),[181,292,707,818,929])
        self.assertCountEqual(solve(2,0),[11*i for i in range(1,10)])
        self.assertCountEqual(solve(2,9),[90])

    def test_968(self):
        solve=load_solution(968)().minCameraCover
        self.assertEqual(solve(TreeNode(0,TreeNode(0,TreeNode(0),TreeNode(0)))),1)
        self.assertEqual(solve(TreeNode(0)),1)
        root=None
        for _ in range(1000):root=TreeNode(0,root)
        self.assertEqual(solve(root),334)

    def test_969(self):
        solve=load_solution(969)().pancakeSort
        rng=random.Random(969)
        for n in [1,4,20,100]:
            arr=rng.sample(range(1,n+1),n)
            values=arr[:];flips=solve(arr)
            self.assertLessEqual(len(flips),10*n)
            for k in flips:
                self.assertTrue(1<=k<=n)
                values[:k]=reversed(values[:k])
            self.assertEqual(values,list(range(1,n+1)))

    def test_970(self):
        solve=load_solution(970)().powerfulIntegers
        self.assertCountEqual(solve(2,3,10),[2,3,4,5,7,9,10])
        self.assertCountEqual(solve(3,5,15),[2,4,6,8,10,14])
        self.assertEqual(solve(1,1,10),[2])
        self.assertEqual(solve(1,1,0),[])

    def test_971(self):
        solve=load_solution(971)().flipMatchVoyage
        root=TreeNode(1,TreeNode(2),TreeNode(3))
        self.assertEqual(solve(root,[2,1,3]),[-1])
        self.assertEqual(solve(root,[1,3,2]),[1])
        self.assertEqual(solve(root,[1,2,3]),[])

    def test_972(self):
        solve=load_solution(972)().isRationalEqual
        self.assertTrue(solve("0.(52)","0.5(25)"))
        self.assertTrue(solve("0.1666(6)","0.166(66)"))
        self.assertTrue(solve("0.9(9)","1."))
        self.assertTrue(solve("1.000(0)","1"))
        self.assertFalse(solve("0.1(6)","0.16"))

    def test_973(self):
        solve=load_solution(973)().kClosest
        self.assertEqual(solve([[1,3],[-2,2]],1),[[-2,2]])
        self.assertCountEqual(map(tuple,solve([[3,3],[5,-1],[-2,4]],2)),[(3,3),(-2,4)])

    def test_974(self):
        solve=load_solution(974)().subarraysDivByK
        self.assertEqual(solve([4,5,0,-2,-3,1],5),7)
        self.assertEqual(solve([5],9),0)
        self.assertEqual(solve([0]*30_000,2),30_000*30_001//2)

    def test_975(self):
        solve=load_solution(975)().oddEvenJumps
        self.assertEqual(solve([10,13,12,14,15]),2)
        self.assertEqual(solve([2,3,1,1,4]),3)
        self.assertEqual(solve([5,1,3,4,2]),3)
        self.assertEqual(solve([1]*20_000),20_000)

    def test_976(self):
        solve=load_solution(976)().largestPerimeter
        self.assertEqual(solve([2,1,2]),5)
        self.assertEqual(solve([1,2,1,10]),0)
        self.assertEqual(solve([3,2,3,4]),10)

    def test_977(self):
        solve=load_solution(977)().sortedSquares
        self.assertEqual(solve([-4,-1,0,3,10]),[0,1,9,16,100])
        self.assertEqual(solve([-7,-3,2,3,11]),[4,9,9,49,121])
        self.assertEqual(solve([-3,-2,-1]),[1,4,9])

    def test_978(self):
        solve=load_solution(978)().maxTurbulenceSize
        self.assertEqual(solve([9,4,2,10,7,8,8,1,9]),5)
        self.assertEqual(solve([4,8,12,16]),2)
        self.assertEqual(solve([100]),1)
        self.assertEqual(solve([1,1,1]),1)

    def test_979(self):
        solve=load_solution(979)().distributeCoins
        self.assertEqual(solve(TreeNode(3,TreeNode(0),TreeNode(0))),2)
        self.assertEqual(solve(TreeNode(0,TreeNode(3),TreeNode(0))),3)
        self.assertEqual(solve(TreeNode(1)),0)

    def test_980(self):
        solve=load_solution(980)().uniquePathsIII
        self.assertEqual(solve([[1,0,0,0],[0,0,0,0],[0,0,2,-1]]),2)
        self.assertEqual(solve([[1,0,0,0],[0,0,0,0],[0,0,0,2]]),4)
        self.assertEqual(solve([[0,1],[2,0]]),0)
        self.assertEqual(solve([[1,2]]),1)


class Differential961To980Tests(unittest.TestCase):
    def test_962_against_all_pairs(self):
        solve=load_solution(962)().maxWidthRamp
        rng=random.Random(962)
        for _ in range(150):
            a=[rng.randrange(15) for _ in range(rng.randint(2,25))]
            self.assertEqual(solve(a),max(j-i for i in range(len(a)) for j in range(i,len(a)) if a[i]<=a[j]))

    def test_963_against_perpendicular_corners(self):
        solve=load_solution(963)().minAreaFreeRect
        rng=random.Random(963)
        for _ in range(100):
            pts=rng.sample(list(product(range(5),repeat=2)),rng.randint(1,20));pool=set(pts)
            areas=[]
            for x,y in pts:
                for (a,b),(c,d) in combinations([p for p in pts if p!=(x,y)],2):
                    dx,dy=a-x,b-y;ex,ey=c-x,d-y
                    if dx*ex+dy*ey==0 and (a+c-x,b+d-y) in pool:
                        areas.append(abs(dx*ey-dy*ex))
            self.assertEqual(solve([list(p) for p in pts]),min(areas,default=0))

    def test_964_against_small_weighted_integer_search(self):
        solve=load_solution(964)().leastOpsExpressTarget
        for x in range(2,8):
            # Independent bounded shortest path over signed sums of powers.
            powers=[];p=1;i=0
            while p<=500:
                powers.append((p,2 if i==0 else i))
                p*=x;i+=1
            distances={0:0};queue=[(0,0)]
            while queue:
                cost,v=heapq.heappop(queue)
                if cost!=distances[v]:continue
                for power,unit in powers:
                    for nxt in (v+power,v-power):
                        if -500<=nxt<=500 and cost+unit<distances.get(nxt,10**9):
                            distances[nxt]=cost+unit;heapq.heappush(queue,(cost+unit,nxt))
            for t in range(1,50):
                self.assertEqual(solve(x,t),distances[t]-1,(x,t))

    def test_968_against_every_camera_subset(self):
        solve=load_solution(968)().minCameraCover
        rng=random.Random(968)
        for _ in range(100):
            n=rng.randint(1,10);nodes=[TreeNode(0) for _ in range(n)]
            parents=[None]*n;slots=[(0,"left"),(0,"right")]
            for i in range(1,n):
                j,attr=slots.pop(rng.randrange(len(slots)))
                setattr(nodes[j],attr,nodes[i]);parents[i]=j
                slots.extend([(i,"left"),(i,"right")])
            covered=[{i} | ({parents[i]} if parents[i] is not None else set()) |
                     {j for j,p in enumerate(parents) if p==i} for i in range(n)]
            expected=next(k for k in range(1,n+1) if any(len(set().union(*(covered[i] for i in mask)))==n
                                                              for mask in combinations(range(n),k)))
            self.assertEqual(solve(nodes[0]),expected)

    def test_974_against_subarrays(self):
        solve=load_solution(974)().subarraysDivByK
        rng=random.Random(974)
        for _ in range(150):
            arr=[rng.randint(-10,10) for _ in range(rng.randint(1,20))];k=rng.randint(2,8)
            self.assertEqual(solve(arr,k),sum(sum(arr[i:j])%k==0 for i in range(len(arr)) for j in range(i+1,len(arr)+1)))

    def test_975_against_direct_jump_selection(self):
        solve=load_solution(975)().oddEvenJumps
        rng=random.Random(975)
        for _ in range(200):
            arr=[rng.randint(0,10) for _ in range(rng.randint(1,20))]
            def reaches(i):
                odd=True
                while i<len(arr)-1:
                    choices=[j for j in range(i+1,len(arr)) if (arr[j]>=arr[i] if odd else arr[j]<=arr[i])]
                    if not choices:return False
                    i=min(choices,key=lambda j:(arr[j] if odd else -arr[j],j))
                    odd=not odd
                return True
            self.assertEqual(solve(arr),sum(reaches(i) for i in range(len(arr))))

    def test_978_against_all_subarrays(self):
        solve=load_solution(978)().maxTurbulenceSize
        rng=random.Random(978)
        for _ in range(120):
            arr=[rng.randrange(5) for _ in range(rng.randint(1,16))]
            best=1
            for i in range(len(arr)):
                for j in range(i+1,len(arr)):
                    d=[arr[p]-arr[p-1] for p in range(i+1,j+1)]
                    if all(d) and all(a*b<0 for a,b in zip(d,d[1:])):best=max(best,j-i+1)
            self.assertEqual(solve(arr),best)


if __name__=="__main__":
    unittest.main()
