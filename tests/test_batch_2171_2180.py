from itertools import combinations, permutations
import unittest
from tests.helpers import load_solution


class Batch2171To2180Tests(unittest.TestCase):
    def test_2171(self):
        solve = load_solution(2171)().minimumRemoval
        self.assertEqual(solve([4,1,6,5]), 4)
        self.assertEqual(solve([2,10,3,2]), 7)
        self.assertEqual(solve([7]), 0)

    def test_2172(self):
        solve = load_solution(2172)().maximumANDSum
        self.assertEqual(solve([1,2,3,4,5,6], 3), 9)
        self.assertEqual(solve([1,3,10,4,7,1], 9), 24)
        self.assertEqual(solve([1], 1), 1)

    def test_2176(self):
        solve = load_solution(2176)().countPairs
        self.assertEqual(solve([3,1,2,2,2,1,3], 2), 4)
        self.assertEqual(solve([1,2,3,4], 1), 0)

    def test_2177(self):
        solve = load_solution(2177)().sumOfThree
        self.assertEqual(solve(33), [10,11,12])
        self.assertEqual(solve(4), [])
        self.assertEqual(solve(0), [-1,0,1])

    def test_2178(self):
        solve = load_solution(2178)().maximumEvenSplit
        self.assertEqual(solve(7), [])
        for total in range(2, 100, 2):
            values = solve(total)
            self.assertEqual(sum(values), total)
            self.assertEqual(len(values), len(set(values)))
            self.assertTrue(all(value > 0 and value % 2 == 0 for value in values))
            self.assertGreater((len(values) + 1) * (len(values) + 2), total)

    def test_2179(self):
        solve = load_solution(2179)().goodTriplets
        self.assertEqual(solve([2,0,1,3],[0,1,2,3]), 1)
        for first in permutations(range(4)):
            for second in permutations(range(4)):
                positions = [second.index(value) for value in first]
                expected = sum(a < b < c for a,b,c in combinations(positions,3))
                self.assertEqual(solve(first,second), expected)

    def test_2180(self):
        solve = load_solution(2180)().countEven
        count = 0
        for n in range(1, 1001):
            count += sum(map(int,str(n))) % 2 == 0
            self.assertEqual(solve(n), count)
