from collections import Counter
from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2271To2280Tests(unittest.TestCase):
    def test_2271(self):
        solve = load_solution(2271)().maximumWhiteTiles
        self.assertEqual(solve([[1,5],[10,11],[12,18],[20,25],[30,32]],10), 9)
        self.assertEqual(solve([[10,11],[1,1]],2), 2)
        self.assertEqual(solve([[10,12],[20,21]],4), 3)

    def test_2272(self):
        solve = load_solution(2272)().largestVariance
        self.assertEqual(solve('aababbb'), 3)
        for chars in product('abc',repeat=5):
            s = ''.join(chars)
            expected = 0
            for i in range(len(s)):
                for j in range(i+1,len(s)+1):
                    counts = Counter(s[i:j]).values()
                    expected = max(expected,max(counts)-min(counts))
            self.assertEqual(solve(s), expected)

    def test_2273(self):
        solve = load_solution(2273)().removeAnagrams
        self.assertEqual(solve(['abba','baba','bbaa','cd','cd']), ['abba','cd'])
        self.assertEqual(solve(['a','b','a']), ['a','b','a'])

    def test_2274(self):
        solve = load_solution(2274)().maxConsecutive
        self.assertEqual(solve(2,9,[4,6]), 3)
        self.assertEqual(solve(6,8,[7,6,8]), 0)

    def test_2275(self):
        solve = load_solution(2275)().largestCombination
        self.assertEqual(solve([16,17,71,62,12,24,14]), 4)
        self.assertEqual(solve([8,8]), 2)

    def test_2276(self):
        intervals = load_solution(2276,'CountIntervals')()
        self.assertEqual(intervals.count(), 0)
        covered = set()
        for a,b in [(2,3),(7,10),(5,8),(6,6),(1,100),(100,110)]:
            intervals.add(a,b)
            covered.update(range(a,b+1))
            self.assertEqual(intervals.count(), len(covered))
        intervals.add(1,10**9)
        self.assertEqual(intervals.count(), 10**9)

    def test_2278(self):
        solve = load_solution(2278)().percentageLetter
        self.assertEqual(solve('foobar','o'), 33)
        self.assertEqual(solve('jjjj','k'), 0)

    def test_2279(self):
        solve = load_solution(2279)().maximumBags
        self.assertEqual(solve([2,3,4,5],[1,2,4,4],2), 3)
        self.assertEqual(solve([10,2,2],[2,2,0],100), 3)

    def test_2280(self):
        solve = load_solution(2280)().minimumLines
        self.assertEqual(solve([[1,7],[2,6],[3,5],[4,4],[5,4],[6,3],[7,2],[8,1]]), 3)
        self.assertEqual(solve([[3,4],[1,2],[2,3]]), 1)
        self.assertEqual(solve([[10,42]]), 0)
