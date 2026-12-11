import random
import unittest
from itertools import product

from tests.helpers import load_solution, linked_list, tree_values


class Batch1001To1020Tests(unittest.TestCase):
    def test_1001(self):
        solve = load_solution(1001)().gridIllumination
        self.assertEqual(solve(5, [[0,0],[4,4]], [[1,1],[1,0]]), [1,0])
        self.assertEqual(solve(5, [[0,0],[0,0]], [[0,0],[0,1]]), [1,0])
        self.assertEqual(solve(10**9, [[0,0]], [[999999999,999999999]]), [1])

    def test_1002(self):
        solve = load_solution(1002)().commonChars
        self.assertEqual(sorted(solve(["bella","label","roller"])), ["e","l","l"])
        self.assertEqual(solve(["a","b"]), [])

    def test_1003(self):
        solve = load_solution(1003)().isValid
        self.assertTrue(solve("aabcbc"))
        self.assertTrue(solve("abcabcababcc"))
        self.assertFalse(solve("abccba"))
        self.assertFalse(solve("cab"))

    def test_1004(self):
        solve = load_solution(1004)().longestOnes
        self.assertEqual(solve([1,1,1,0,0,0,1,1,1,1,0], 2), 6)
        self.assertEqual(solve([0,0,0], 0), 0)
        self.assertEqual(solve([0,0,0], 3), 3)

    def test_1005(self):
        solve = load_solution(1005)().largestSumAfterKNegations
        self.assertEqual(solve([4,2,3], 1), 5)
        self.assertEqual(solve([3,-1,0,2], 3), 6)
        self.assertEqual(solve([2,-3,-1,5,-4], 2), 13)

    def test_1006(self):
        solve = load_solution(1006)().clumsy
        self.assertEqual([solve(n) for n in range(1,11)], [1,2,6,7,7,8,6,9,11,12])

    def test_1007(self):
        solve = load_solution(1007)().minDominoRotations
        self.assertEqual(solve([2,1,2,4,2,2],[5,2,6,2,3,2]), 2)
        self.assertEqual(solve([3,5,1,2,3],[3,6,3,3,4]), -1)
        self.assertEqual(solve([1,1],[1,1]), 0)

    def test_1008(self):
        solve = load_solution(1008)().bstFromPreorder
        self.assertEqual(tree_values(solve([8,5,1,7,10,12])),
                         (8,(5,(1,None,None),(7,None,None)),(10,None,(12,None,None))))
        self.assertEqual(tree_values(solve([1,3])), (1,None,(3,None,None)))
        self.assertEqual(tree_values(solve([3,2,1])), (3,(2,(1,None,None),None),None))

    def test_1009(self):
        solve = load_solution(1009)().bitwiseComplement
        self.assertEqual([solve(n) for n in [0,5,7,10]], [1,2,0,5])

    def test_1010(self):
        solve = load_solution(1010)().numPairsDivisibleBy60
        self.assertEqual(solve([30,20,150,100,40]), 3)
        self.assertEqual(solve([60]*1000), 499500)

    def test_1011(self):
        solve = load_solution(1011)().shipWithinDays
        self.assertEqual(solve(list(range(1,11)),5), 15)
        self.assertEqual(solve([3,2,2,4,1,4],3), 6)
        self.assertEqual(solve([1,2,3],1), 6)
        self.assertEqual(solve([1,2,3],3), 3)

    def test_1012(self):
        solve = load_solution(1012)().numDupDigitsAtMostN
        self.assertEqual(solve(20), 1)
        self.assertEqual(solve(100), 10)
        self.assertEqual(solve(1000), 262)
        self.assertEqual(solve(10**9), 994388230)
        running = 0
        for n in range(1,5000):
            running += len(set(str(n))) != len(str(n))
            if n % 17 == 0:
                self.assertEqual(solve(n), running)

    def test_1013(self):
        solve = load_solution(1013)().canThreePartsEqualSum
        self.assertTrue(solve([0,2,1,-6,6,-7,9,1,2,0,1]))
        self.assertFalse(solve([0,2,1,-6,6,7,9,-1,2,0,1]))
        self.assertTrue(solve([0,0,0,0]))
        self.assertFalse(solve([0,1,-1]))
        self.assertTrue(solve([-1,-1,-1]))

    def test_1014(self):
        solve = load_solution(1014)().maxScoreSightseeingPair
        self.assertEqual(solve([8,1,5,2,6]), 11)
        self.assertEqual(solve([1,2]), 2)
        self.assertEqual(solve([1,1]), 1)

    def test_1015(self):
        solve = load_solution(1015)().smallestRepunitDivByK
        self.assertEqual([solve(k) for k in [1,2,3,5,7,11]], [1,-1,3,-1,6,2])

    def test_1016(self):
        solve = load_solution(1016)().queryString
        self.assertTrue(solve("0110",3))
        self.assertFalse(solve("0110",4))
        self.assertFalse(solve("1"*1000,10**9))
        for length in range(1,7):
            for bits in product("01",repeat=length):
                s = "".join(bits)
                for n in range(1,12):
                    self.assertEqual(solve(s,n), all(bin(i)[2:] in s for i in range(1,n+1)))

    def test_1017(self):
        solve = load_solution(1017)().baseNeg2
        self.assertEqual([solve(n) for n in [0,1,2,3,4]], ["0","1","110","111","100"])
        for n in range(1000):
            result = solve(n)
            self.assertEqual(sum(int(bit)*(-2)**i for i,bit in enumerate(reversed(result))), n)
            self.assertTrue(n == 0 or result.startswith("1"))

    def test_1018(self):
        solve = load_solution(1018)().prefixesDivBy5
        self.assertEqual(solve([0,1,1]), [True,False,False])
        self.assertEqual(solve([1,0,1]), [False,False,True])
        self.assertEqual(solve([0]*10000), [True]*10000)

    def test_1019(self):
        solve = load_solution(1019)().nextLargerNodes
        self.assertEqual(solve(linked_list([2,1,5])), [5,5,0])
        self.assertEqual(solve(linked_list([2,7,4,3,5])), [7,0,5,5,0])
        self.assertEqual(solve(linked_list([2,2,2])), [0,0,0])

    def test_1020(self):
        solve = load_solution(1020)().numEnclaves
        self.assertEqual(solve([[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]), 3)
        self.assertEqual(solve([[0,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,0]]), 0)
        self.assertEqual(solve([[1]*500 for _ in range(500)]), 0)

    def test_randomized_illumination(self):
        solve = load_solution(1001)().gridIllumination
        rng = random.Random(1001)
        for _ in range(100):
            n = rng.randint(1,7)
            lamps = [[rng.randrange(n),rng.randrange(n)] for _ in range(12)]
            queries = [[rng.randrange(n),rng.randrange(n)] for _ in range(10)]
            active = set(map(tuple,lamps))
            expected = []
            for r,c in queries:
                expected.append(int(any(r==a or c==b or abs(r-a)==abs(c-b) for a,b in active)))
                active = {(a,b) for a,b in active if max(abs(r-a),abs(c-b))>1}
            self.assertEqual(solve(n,lamps,queries), expected)

    def test_randomized_partitions(self):
        solve = load_solution(1013)().canThreePartsEqualSum
        rng = random.Random(1013)
        for _ in range(200):
            arr = [rng.randint(-3,3) for _ in range(rng.randint(3,10))]
            expected = any(sum(arr[:i])==sum(arr[i:j])==sum(arr[j:])
                           for i in range(1,len(arr)-1) for j in range(i+1,len(arr)))
            self.assertEqual(solve(arr),expected)
