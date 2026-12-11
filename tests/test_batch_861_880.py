from itertools import permutations, product
from math import isqrt
import random
import unittest

from tests.helpers import TreeNode, linked_list, list_values, load_solution


class Batch861To880Tests(unittest.TestCase):
    def test_861(self):
        solve = load_solution(861)().matrixScore
        self.assertEqual(solve([[0,0,1,1],[1,0,1,0],[1,1,0,0]]), 39)
        self.assertEqual(solve([[0]]), 1)
        self.assertEqual(solve([[0,0],[1,1]]), 6)

    def test_862(self):
        solve = load_solution(862)().shortestSubarray
        self.assertEqual(solve([1], 1), 1)
        self.assertEqual(solve([1,2], 4), -1)
        self.assertEqual(solve([2,-1,2], 3), 3)
        self.assertEqual(solve([84,-37,32,40,95], 167), 3)
        self.assertEqual(solve([1]*100_000, 100_000),100_000)

    def test_863(self):
        solve = load_solution(863)().distanceK
        five = TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), TreeNode(4)))
        root = TreeNode(3, five, TreeNode(1, TreeNode(0), TreeNode(8)))
        self.assertCountEqual(solve(root, five, 2), [7,4,1])
        self.assertEqual(solve(root, five, 0), [5])
        self.assertEqual(solve(root, five, 1000), [])

    def test_864(self):
        solve = load_solution(864)().shortestPathAllKeys
        self.assertEqual(solve(["@.a..","###.#","b.A.B"]),8)
        self.assertEqual(solve(["@..aA","..B#.","....b"]),6)
        self.assertEqual(solve(["@Aa"]),-1)
        self.assertEqual(solve(["@abcdefABCDEF"]),6)

    def test_865(self):
        solve = load_solution(865)().subtreeWithAllDeepest
        subtree = TreeNode(2,TreeNode(7),TreeNode(4))
        root = TreeNode(3,TreeNode(5,TreeNode(6),subtree),TreeNode(1,TreeNode(0),TreeNode(8)))
        self.assertIs(solve(root),subtree)
        self.assertIs(solve(subtree),subtree)
        single = TreeNode(0)
        self.assertIs(solve(single),single)
        self.assertIs(solve(TreeNode(1,single)),single)

    def test_866(self):
        solve = load_solution(866)().primePalindrome
        self.assertEqual([solve(x) for x in [1,6,8,11,13,100,1000]],[2,7,11,11,101,101,10301])
        value = solve(10**8)
        self.assertGreaterEqual(value,10**8)
        self.assertEqual(str(value),str(value)[::-1])
        self.assertFalse(any(value%d==0 for d in range(2,isqrt(value)+1)))

    def test_867(self):
        solve = load_solution(867)().transpose
        self.assertEqual(solve([[1,2,3],[4,5,6]]),[[1,4],[2,5],[3,6]])
        self.assertEqual(solve([[1],[2]]),[[1,2]])

    def test_868(self):
        solve = load_solution(868)().binaryGap
        self.assertEqual([solve(n) for n in [22,8,5,1,2**29+1]],[2,0,2,0,29])

    def test_869(self):
        solve = load_solution(869)().reorderedPowerOf2
        self.assertTrue(solve(1))
        self.assertTrue(solve(46))
        self.assertTrue(solve(821))
        self.assertFalse(solve(10))
        self.assertFalse(solve(123))

    def test_870(self):
        solve = load_solution(870)().advantageCount
        a,b = [2,7,11,15],[1,10,4,11]
        result = solve(a,b)
        self.assertCountEqual(result,a)
        self.assertEqual(sum(x>y for x,y in zip(result,b)),4)
        self.assertEqual(solve([1,1],[1,1]),[1,1])

    def test_871(self):
        solve = load_solution(871)().minRefuelStops
        self.assertEqual(solve(1,1,[]),0)
        self.assertEqual(solve(100,1,[[10,100]]),-1)
        self.assertEqual(solve(100,10,[[10,60],[20,30],[30,30],[60,40]]),2)
        self.assertEqual(solve(100,50,[[50,50]]),1)

    def test_872(self):
        solve = load_solution(872)().leafSimilar
        a = TreeNode(3,TreeNode(1),TreeNode(5,TreeNode(2),TreeNode(4)))
        b = TreeNode(8,TreeNode(1,TreeNode(1),TreeNode(2)),TreeNode(4))
        self.assertTrue(solve(a,b))
        self.assertFalse(solve(a,TreeNode(0,TreeNode(4),TreeNode(1))))
        self.assertTrue(solve(TreeNode(5),TreeNode(5)))

    def test_873(self):
        solve = load_solution(873)().lenLongestFibSubseq
        self.assertEqual(solve(list(range(1,9))),5)
        self.assertEqual(solve([1,3,7,11,12,14,18]),3)
        self.assertEqual(solve([2,4,8]),0)
        self.assertEqual(solve([1,2,3,5,8,13,21,34]),8)

    def test_874(self):
        solve = load_solution(874)().robotSim
        self.assertEqual(solve([4,-1,3],[]),25)
        self.assertEqual(solve([4,-1,4,-2,4],[[2,4]]),65)
        self.assertEqual(solve([6,-1,-1,6],[[0,0]]),36)
        self.assertEqual(solve([9],[[0,1]]),0)

    def test_875(self):
        solve = load_solution(875)().minEatingSpeed
        self.assertEqual(solve([3,6,7,11],8),4)
        self.assertEqual(solve([30,11,23,4,20],5),30)
        self.assertEqual(solve([30,11,23,4,20],6),23)
        self.assertEqual(solve([10**9],10**9),1)

    def test_876(self):
        solve = load_solution(876)().middleNode
        self.assertEqual(list_values(solve(linked_list([1,2,3,4,5]))),[3,4,5])
        self.assertEqual(list_values(solve(linked_list([1,2,3,4,5,6]))),[4,5,6])
        self.assertEqual(list_values(solve(linked_list([1]))),[1])

    def test_877(self):
        solve = load_solution(877)().stoneGame
        self.assertTrue(solve([5,3,4,5]))
        self.assertTrue(solve([1,2]))

    def test_878(self):
        solve = load_solution(878)().nthMagicalNumber
        self.assertEqual(solve(1,2,3),2)
        self.assertEqual(solve(4,2,3),6)
        self.assertEqual(solve(5,2,2),10)
        self.assertEqual(solve(10**9,40000,40000),(10**9*40000)%(10**9+7))

    def test_879(self):
        solve = load_solution(879)().profitableSchemes
        self.assertEqual(solve(5,3,[2,2],[2,3]),2)
        self.assertEqual(solve(10,5,[2,3,5],[6,7,8]),7)
        self.assertEqual(solve(1,0,[1],[0]),2)
        self.assertEqual(solve(100,0,[1]*100,[0]*100),pow(2,100,10**9+7))

    def test_880(self):
        solve = load_solution(880)().decodeAtIndex
        self.assertEqual(solve("leet2code3",10),"o")
        self.assertEqual(solve("ha22",5),"h")
        self.assertEqual(solve("a2345678999999999999999",1),"a")
        self.assertEqual(solve("abc3",9),"c")


class Differential861To880Tests(unittest.TestCase):
    def test_861_against_every_flip(self):
        solve = load_solution(861)().matrixScore
        rng = random.Random(861)
        for _ in range(80):
            m,n = rng.randint(1,4),rng.randint(1,4)
            grid = [[rng.randrange(2) for _ in range(n)] for _ in range(m)]
            expected = max(sum((grid[r][c]^rows[r]^cols[c]) << (n-c-1)
                               for r in range(m) for c in range(n))
                           for rows in product((0,1),repeat=m) for cols in product((0,1),repeat=n))
            self.assertEqual(solve(grid),expected)

    def test_862_against_subarrays(self):
        solve = load_solution(862)().shortestSubarray
        rng = random.Random(862)
        for _ in range(300):
            nums = [rng.randint(-10,10) for _ in range(rng.randint(1,20))]
            k = rng.randint(1,30)
            expected = min((j-i for i in range(len(nums)) for j in range(i+1,len(nums)+1)
                            if sum(nums[i:j])>=k),default=-1)
            self.assertEqual(solve(nums,k),expected)

    def test_866_against_small_brute_force(self):
        solve = load_solution(866)().primePalindrome
        for n in range(1,500,7):
            p = n
            while p<2 or str(p)!=str(p)[::-1] or any(p%d==0 for d in range(2,isqrt(p)+1)):
                p+=1
            self.assertEqual(solve(n),p)

    def test_870_against_permutations(self):
        solve = load_solution(870)().advantageCount
        rng = random.Random(870)
        for _ in range(70):
            n = rng.randint(1,7)
            a = [rng.randrange(8) for _ in range(n)]
            b = [rng.randrange(8) for _ in range(n)]
            expected = max(sum(x>y for x,y in zip(p,b)) for p in permutations(a))
            result = solve(a,b)
            self.assertCountEqual(result,a)
            self.assertEqual(sum(x>y for x,y in zip(result,b)),expected)

    def test_871_against_dynamic_programming(self):
        solve = load_solution(871)().minRefuelStops
        rng = random.Random(871)
        for _ in range(200):
            target = rng.randint(2,100)
            start = rng.randint(1,target)
            positions = sorted(rng.sample(range(1,target),rng.randint(0,min(10,target-1))))
            stations = [[p,rng.randint(1,50)] for p in positions]
            dp = [start]+[-1]*len(stations)
            for i,(position,fuel) in enumerate(stations):
                for j in range(i,-1,-1):
                    if dp[j]>=position:
                        dp[j+1] = max(dp[j+1], dp[j]+fuel)
            expected = next((i for i,d in enumerate(dp) if d>=target),-1)
            self.assertEqual(solve(target,start,stations),expected)

    def test_879_against_subsets(self):
        solve = load_solution(879)().profitableSchemes
        rng = random.Random(879)
        for _ in range(150):
            m,n,p = rng.randint(1,10),rng.randint(1,12),rng.randint(0,12)
            group = [rng.randint(1,5) for _ in range(m)]
            profit = [rng.randint(0,6) for _ in range(m)]
            expected = sum(sum(g for a,g in zip(mask,group) if a)<=n and
                           sum(v for a,v in zip(mask,profit) if a)>=p
                           for mask in product((0,1),repeat=m))
            self.assertEqual(solve(n,p,group,profit),expected)

    def test_880_against_decoded_strings(self):
        solve = load_solution(880)().decodeAtIndex
        rng = random.Random(880)
        for _ in range(100):
            s = rng.choice("abc")+"".join(rng.choices("abc23",k=rng.randint(1,8)))
            decoded = ""
            for c in s:
                decoded = decoded*int(c) if c.isdigit() else decoded+c
            for k in {1,len(decoded),rng.randint(1,len(decoded))}:
                self.assertEqual(solve(s,k),decoded[k-1])


if __name__ == "__main__":
    unittest.main()
