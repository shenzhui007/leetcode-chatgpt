from itertools import product
from math import gcd
import unittest
from tests.helpers import load_solution


class Batch2311To2320Tests(unittest.TestCase):
    def test_2311(self):
        solve = load_solution(2311)().longestSubsequence
        self.assertEqual(solve('1001010',5), 5)
        self.assertEqual(solve('00101001',1), 6)
        for chars in product('01',repeat=6):
            s = ''.join(chars)
            for budget in (1,5,11):
                possible = [''.join(c for i,c in enumerate(s) if mask>>i&1) for mask in range(1,1<<len(s))]
                safe = [len(candidate) for candidate in possible if int(candidate,2) <= budget]
                self.assertEqual(solve(s,budget), max(safe,default=0))

    def test_2312(self):
        solve = load_solution(2312)().sellingWood
        self.assertEqual(solve(3,5,[[1,4,2],[2,2,7],[2,1,3]]), 19)
        self.assertEqual(solve(4,6,[[3,2,10],[1,4,2],[4,1,3]]), 32)

    def test_2315(self):
        solve = load_solution(2315)().countAsterisks
        self.assertEqual(solve('l|*e*et|c**o|*de|'), 2)
        self.assertEqual(solve('iamprogrammer'), 0)
        self.assertEqual(solve('**||*|*|'), 3)

    def test_2316(self):
        solve = load_solution(2316)().countPairs
        self.assertEqual(solve(3,[[0,1],[0,2],[1,2]]), 0)
        self.assertEqual(solve(7,[[0,2],[0,5],[2,4],[1,6],[5,4]]), 14)
        self.assertEqual(solve(5,[]), 10)

    def test_2317(self):
        solve = load_solution(2317)().maximumXOR
        self.assertEqual(solve([3,2,4,6]), 7)
        self.assertEqual(solve([1,2,3,9,2]), 11)

    def test_2318(self):
        solve = load_solution(2318)().distinctSequences
        for size in range(1,6):
            expected = sum(all(a!=b and gcd(a,b)==1 for a,b in zip(rolls,rolls[1:]))
                           and all(a!=b for a,b in zip(rolls,rolls[2:]))
                           for rolls in product(range(1,7),repeat=size))
            self.assertEqual(solve(size), expected)

    def test_2319(self):
        solve = load_solution(2319)().checkXMatrix
        self.assertTrue(solve([[2,0,0,1],[0,3,1,0],[0,5,2,0],[4,0,0,2]]))
        self.assertFalse(solve([[5,7,0],[0,3,1],[0,5,0]]))

    def test_2320(self):
        solve = load_solution(2320)().countHousePlacements
        self.assertEqual(solve(1), 4)
        self.assertEqual(solve(2), 9)
        self.assertEqual(solve(3), 25)
