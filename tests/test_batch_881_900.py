from collections import Counter, deque
from itertools import combinations, product
import random
import unittest

from tests.helpers import TreeNode, load_solution, tree_values


class Batch881To900Tests(unittest.TestCase):
    def test_881(self):
        solve = load_solution(881)().numRescueBoats
        self.assertEqual(solve([1,2],3),1)
        self.assertEqual(solve([3,2,2,1],3),3)
        self.assertEqual(solve([3,5,3,4],5),4)
        self.assertEqual(solve([1]*50_000,2),25_000)

    def test_882(self):
        solve = load_solution(882)().reachableNodes
        self.assertEqual(solve([[0,1,10],[0,2,1],[1,2,2]],6,3),13)
        self.assertEqual(solve([[0,1,4],[1,2,6],[0,2,8],[1,3,1]],10,4),23)
        self.assertEqual(solve([[1,2,4]],17,3),1)
        self.assertEqual(solve([[0,1,0]],0,2),1)
        self.assertEqual(solve([[0,1,10000]],10_000,2),10_001)

    def test_883(self):
        solve = load_solution(883)().projectionArea
        self.assertEqual(solve([[1,2],[3,4]]),17)
        self.assertEqual(solve([[2]]),5)
        self.assertEqual(solve([[1,0],[0,2]]),8)
        self.assertEqual(solve([[0]]),0)

    def test_884(self):
        solve = load_solution(884)().uncommonFromSentences
        self.assertCountEqual(solve("this apple is sweet","this apple is sour"),["sweet","sour"])
        self.assertEqual(solve("apple apple","banana"),["banana"])
        self.assertEqual(solve("same","same"),[])

    def test_885(self):
        solve = load_solution(885)().spiralMatrixIII
        self.assertEqual(solve(1,4,0,0),[[0,0],[0,1],[0,2],[0,3]])
        self.assertEqual(solve(1,1,0,0),[[0,0]])
        result = solve(5,6,1,4)
        self.assertEqual(result[:9],[[1,4],[1,5],[2,5],[2,4],[2,3],[1,3],[0,3],[0,4],[0,5]])
        self.assertCountEqual(map(tuple,result),product(range(5),range(6)))
        self.assertCountEqual(map(tuple,solve(100,1,0,0)),product(range(100),range(1)))

    def test_886(self):
        solve = load_solution(886)().possibleBipartition
        self.assertTrue(solve(4,[[1,2],[1,3],[2,4]]))
        self.assertFalse(solve(3,[[1,2],[1,3],[2,3]]))
        self.assertTrue(solve(2000,[[i,i+1] for i in range(1,2000)]))
        self.assertFalse(solve(5,[[2,3],[3,4],[2,4]]))

    def test_887(self):
        solve = load_solution(887)().superEggDrop
        self.assertEqual(solve(1,2),2)
        self.assertEqual(solve(2,6),3)
        self.assertEqual(solve(3,14),4)
        self.assertEqual(solve(1,10_000),10_000)
        self.assertEqual(solve(100,10_000),14)

    def test_888(self):
        solve = load_solution(888)().fairCandySwap
        self.assertEqual(solve([1,1],[2,2]),[1,2])
        self.assertEqual(solve([2],[1,3]),[2,3])
        self.assertEqual(solve([4,5],[1,2]),[4,1])

    def test_889(self):
        solve = load_solution(889)().constructFromPrePost
        def pre(node):
            return [node.val]+pre(node.left)+pre(node.right) if node else []
        def post(node):
            return post(node.left)+post(node.right)+[node.val] if node else []
        for a,b in [([1,2,4,5,3,6,7],[4,5,2,6,7,3,1]),([1],[1]),([1,2,3],[3,2,1])]:
            root = solve(a,b)
            self.assertEqual(pre(root),a)
            self.assertEqual(post(root),b)

    def test_890(self):
        solve = load_solution(890)().findAndReplacePattern
        self.assertCountEqual(solve(["abc","deq","mee","aqq","dkd","ccc"],"abb"),["mee","aqq"])
        self.assertCountEqual(solve(["a","b","c"],"a"),["a","b","c"])
        self.assertEqual(solve(["ab","aa"],"xy"),["ab"])

    def test_891(self):
        solve = load_solution(891)().sumSubseqWidths
        self.assertEqual(solve([2,1,3]),6)
        self.assertEqual(solve([2]),0)
        self.assertEqual(solve([2,2,2]),0)
        self.assertEqual(solve([1,2]),1)

    def test_892(self):
        solve = load_solution(892)().surfaceArea
        self.assertEqual(solve([[1,2],[3,4]]),34)
        self.assertEqual(solve([[1,1,1],[1,0,1],[1,1,1]]),32)
        self.assertEqual(solve([[2,2,2],[2,1,2],[2,2,2]]),46)
        self.assertEqual(solve([[0]]),0)

    def test_893(self):
        solve = load_solution(893)().numSpecialEquivGroups
        self.assertEqual(solve(["abcd","cdab","cbad","xyzz","zzxy","zzyx"]),3)
        self.assertEqual(solve(["abc","acb","bac","bca","cab","cba"]),3)
        self.assertEqual(solve(["a","a"]),1)

    def test_894(self):
        solve = load_solution(894)().allPossibleFBT
        self.assertEqual(solve(2),[])
        self.assertEqual(len(solve(3)),1)
        trees = solve(7)
        self.assertEqual(len(trees),5)
        self.assertEqual(len({tree_values(t) for t in trees}),5)
        visited = set()
        def valid(node):
            if node is None:
                return 0
            self.assertNotIn(id(node),visited)
            visited.add(id(node))
            self.assertEqual(node.val,0)
            self.assertEqual(node.left is None,node.right is None)
            return 1+valid(node.left)+valid(node.right)
        self.assertTrue(all(valid(tree)==7 for tree in trees))

    def test_895(self):
        stack = load_solution(895,"FreqStack")()
        for value in [5,7,5,7,4,5]:
            stack.push(value)
        self.assertEqual([stack.pop() for _ in range(4)],[5,7,5,4])
        stack.push(0)
        self.assertEqual(stack.pop(),0)

    def test_896(self):
        solve = load_solution(896)().isMonotonic
        self.assertTrue(solve([1,2,2,3]))
        self.assertTrue(solve([6,5,4,4]))
        self.assertFalse(solve([1,3,2]))
        self.assertTrue(solve([1]))

    def test_897(self):
        solve = load_solution(897)().increasingBST
        original = [TreeNode(i) for i in range(1,8)]
        a,b,c,d,e,f,g = original
        d.left = b; d.right = f; b.left = a; b.right = c; f.left = e; f.right = g
        node = solve(d)
        for expected in original:
            self.assertIs(node,expected)
            self.assertIsNone(node.left)
            node = node.right
        self.assertIsNone(node)

    def test_898(self):
        solve = load_solution(898)().subarrayBitwiseORs
        self.assertEqual(solve([0]),1)
        self.assertEqual(solve([1,1,2]),3)
        self.assertEqual(solve([1,2,4]),6)
        self.assertEqual(solve([3]*50_000),1)

    def test_899(self):
        solve = load_solution(899)().orderlyQueue
        self.assertEqual(solve("cba",1),"acb")
        self.assertEqual(solve("baaca",3),"aaabc")
        self.assertEqual(solve("aaaa",1),"aaaa")
        self.assertEqual(solve("z",1),"z")

    def test_900(self):
        cls = load_solution(900,"RLEIterator")
        rle = cls([3,8,0,9,2,5])
        self.assertEqual([rle.next(n) for n in [2,1,1,2]], [8,8,5,-1])
        rle = cls([0,1,10**9,7])
        self.assertEqual(rle.next(10**9),7)
        self.assertEqual(rle.next(1),-1)


class Differential881To900Tests(unittest.TestCase):
    def test_881_against_pair_search(self):
        solve = load_solution(881)().numRescueBoats
        rng = random.Random(881)
        def brute(a,limit):
            if not a: return 0
            best = 1+brute(a[1:],limit)
            for j in range(1,len(a)):
                if a[0]+a[j]<=limit:
                    best = min(best,1+brute(a[1:j]+a[j+1:],limit))
            return best
        for _ in range(100):
            a = [rng.randint(1,8) for _ in range(rng.randint(1,8))]
            self.assertEqual(solve(a,8),brute(a,8),a)

    def test_882_against_expanded_graph(self):
        solve = load_solution(882)().reachableNodes
        rng = random.Random(882)
        for _ in range(150):
            n = rng.randint(1,7)
            edges = [[a,b,rng.randint(0,4)] for a,b in combinations(range(n),2) if rng.random()<0.35]
            graph = [[] for _ in range(n)]
            for a,b,k in edges:
                u=a
                for _ in range(k):
                    v=len(graph);graph.append([])
                    graph[u].append(v);graph[v].append(u);u=v
                graph[u].append(b);graph[b].append(u)
            moves = rng.randint(0,12)
            reached={0};queue=deque([(0,0)])
            while queue:
                u,d=queue.popleft()
                if d==moves: continue
                for v in graph[u]:
                    if v not in reached:
                        reached.add(v);queue.append((v,d+1))
            self.assertEqual(solve(edges,moves,n),len(reached))

    def test_886_against_color_assignments(self):
        solve = load_solution(886)().possibleBipartition
        rng = random.Random(886)
        for _ in range(100):
            n=rng.randint(1,8)
            dislikes=[[a,b] for a,b in combinations(range(1,n+1),2) if rng.random()<0.4]
            expected=any(all(colors[a-1]!=colors[b-1] for a,b in dislikes)
                         for colors in product((0,1),repeat=n))
            self.assertEqual(solve(n,dislikes),expected)

    def test_887_against_direct_minimax_dp(self):
        solve = load_solution(887)().superEggDrop
        floors=25
        dp=[[0]*(floors+1) for _ in range(6)]
        dp[1]=list(range(floors+1))
        for k in range(2,6):
            for n in range(1,floors+1):
                dp[k][n]=1+min(max(dp[k-1][x-1],dp[k][n-x]) for x in range(1,n+1))
        for k in range(1,6):
            for n in range(1,floors+1):
                self.assertEqual(solve(k,n),dp[k][n])

    def test_891_against_subsets(self):
        solve=load_solution(891)().sumSubseqWidths
        rng=random.Random(891)
        for _ in range(150):
            arr=[rng.randint(1,15) for _ in range(rng.randint(1,9))]
            expected=sum(max(p)-min(p) for k in range(1,len(arr)+1) for p in combinations(arr,k))
            self.assertEqual(solve(arr),expected)

    def test_892_against_exposed_cube_faces(self):
        solve=load_solution(892)().surfaceArea
        rng=random.Random(892)
        for _ in range(100):
            n=rng.randint(1,5)
            grid=[[rng.randint(0,4) for _ in range(n)] for _ in range(n)]
            cubes={(r,c,z) for r,row in enumerate(grid) for c,h in enumerate(row) for z in range(h)}
            expected=sum((r+dr,c+dc,z+dz) not in cubes for r,c,z in cubes
                         for dr,dc,dz in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
            self.assertEqual(solve(grid),expected)

    def test_895_against_direct_stack(self):
        cls=load_solution(895,"FreqStack")
        stack=cls();values=[];rng=random.Random(895)
        for _ in range(1000):
            if not values or rng.random()<0.6:
                value=rng.randrange(8);stack.push(value);values.append(value)
            else:
                count=Counter(values)
                i=max(range(len(values)),key=lambda i:(count[values[i]],i))
                self.assertEqual(stack.pop(),values.pop(i))

    def test_898_against_subarray_ors(self):
        solve=load_solution(898)().subarrayBitwiseORs
        rng=random.Random(898)
        for _ in range(200):
            arr=[rng.randrange(32) for _ in range(rng.randint(1,20))]
            result=set()
            for i in range(len(arr)):
                value=0
                for j in range(i,len(arr)):
                    value|=arr[j];result.add(value)
            self.assertEqual(solve(arr),len(result))


if __name__ == "__main__":
    unittest.main()
