from functools import lru_cache
from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2421To2430Tests(unittest.TestCase):
    def test_2421(self):
        solve = load_solution(2421)().numberOfGoodPaths
        self.assertEqual(solve([1,3,2,1,3],[[0,1],[0,2],[2,3],[2,4]]), 6)
        self.assertEqual(solve([1,1,1],[[0,1],[1,2]]), 6)
        self.assertEqual(solve([2,1,2],[[0,1],[1,2]]), 4)

    def test_2423(self):
        solve = load_solution(2423)().equalFrequency
        self.assertTrue(solve('abcc'))
        self.assertFalse(solve('aazz'))
        self.assertTrue(solve('aaa'))

    def test_2424(self):
        uploads = load_solution(2424,'LUPrefix')(4)
        uploads.upload(3)
        self.assertEqual(uploads.longest(),0)
        uploads.upload(1)
        self.assertEqual(uploads.longest(),1)
        uploads.upload(2)
        self.assertEqual(uploads.longest(),3)
        uploads.upload(4)
        self.assertEqual(uploads.longest(),4)

    def test_2425(self):
        solve = load_solution(2425)().xorAllNums
        self.assertEqual(solve([2,1,3],[10,2,5,0]),13)
        self.assertEqual(solve([1,2],[3,4]),0)

    def test_2426(self):
        solve = load_solution(2426)().numberOfPairs
        self.assertEqual(solve([3,2,5],[2,2,1],1),3)
        for a in product(range(3),repeat=4):
            b = [2,1,0,1]
            for diff in (-1,0,1):
                expected = sum(a[i]-b[i] <= a[j]-b[j]+diff for i in range(4) for j in range(i+1,4))
                self.assertEqual(solve(a,b,diff),expected)

    def test_2427(self):
        solve = load_solution(2427)().commonFactors
        self.assertEqual(solve(12,6),4)
        self.assertEqual(solve(25,30),2)
        self.assertEqual(solve(36,36),9)

    def test_2428(self):
        solve = load_solution(2428)().maxSum
        self.assertEqual(solve([[6,2,1,3],[4,2,1,5],[9,2,8,7],[4,1,2,9]]),30)
        self.assertEqual(solve([[1]*3 for _ in range(3)]),7)

    def test_2429(self):
        solve = load_solution(2429)().minimizeXor
        for a,b in product(range(1,16),repeat=2):
            expected = min((x for x in range(16) if x.bit_count()==b.bit_count()),key=lambda x:x^a)
            self.assertEqual(solve(a,b),expected)

    def test_2430(self):
        solve = load_solution(2430)().deleteString

        @lru_cache(None)
        def brute(s):
            return max([1] + [1+brute(s[i:]) for i in range(1,len(s)//2+1) if s[:i]==s[i:2*i]])

        for chars in product('ab',repeat=8):
            s = ''.join(chars)
            self.assertEqual(solve(s),brute(s))
        self.assertEqual(solve('abcabcdabc'),2)
