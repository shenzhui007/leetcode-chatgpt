from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2361To2370Tests(unittest.TestCase):
    def test_2363(self):
        solve = load_solution(2363)().mergeSimilarItems
        self.assertEqual(solve([[1,1],[4,5],[3,8]],[[3,1],[1,5]]), [[1,6],[3,9],[4,5]])
        self.assertEqual(solve([[1,2]],[[2,3]]), [[1,2],[2,3]])

    def test_2364(self):
        solve = load_solution(2364)().countBadPairs
        self.assertEqual(solve([4,1,3,3]), 5)
        self.assertEqual(solve([1,2,3,4,5]), 0)

    def test_2365(self):
        solve = load_solution(2365)().taskSchedulerII
        self.assertEqual(solve([1,2,1,2,3,1],3), 9)
        self.assertEqual(solve([5,8,8,5],2), 6)

    def test_2366(self):
        solve = load_solution(2366)().minimumReplacement
        self.assertEqual(solve([3,9,3]), 2)
        self.assertEqual(solve([1,2,3,4,5]), 0)
        self.assertEqual(solve([19,7,2,24,11,16,1]), 73)

    def test_2367(self):
        solve = load_solution(2367)().arithmeticTriplets
        self.assertEqual(solve([0,1,4,6,7,10],3), 2)
        self.assertEqual(solve([4,5,6,7,8,9],2), 2)

    def test_2368(self):
        solve = load_solution(2368)().reachableNodes
        self.assertEqual(solve(7,[[0,1],[1,2],[3,1],[4,0],[0,5],[5,6]],[4,5]), 4)
        self.assertEqual(solve(2,[[0,1]],[1]), 1)

    def test_2369(self):
        solve = load_solution(2369)().validPartition
        self.assertTrue(solve([4,4,4,5,6]))
        self.assertFalse(solve([1,1,1,2]))
        self.assertTrue(solve([1,2,3,3,3]))

    def test_2370(self):
        solve = load_solution(2370)().longestIdealString
        self.assertEqual(solve('acfgbd',2), 4)
        for chars in product('ace',repeat=5):
            for limit in (0,2,4):
                best = 0
                for mask in range(1<<5):
                    subsequence = [char for i,char in enumerate(chars) if mask>>i&1]
                    if all(abs(ord(a)-ord(b)) <= limit for a,b in zip(subsequence,subsequence[1:])):
                        best = max(best,len(subsequence))
                self.assertEqual(solve(''.join(chars),limit), best)
