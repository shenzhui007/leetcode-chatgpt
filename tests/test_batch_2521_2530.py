from itertools import combinations_with_replacement, product
import unittest

from tests.helpers import load_solution


class Batch2521To2530Tests(unittest.TestCase):
    def test_2521(self):
        solve = load_solution(2521)().distinctPrimeFactors
        self.assertEqual(solve([2, 4, 3, 7, 10, 6]), 4)
        self.assertEqual(solve([997, 997, 49]), 2)

    def test_2522(self):
        solve = load_solution(2522)().minimumPartition
        self.assertEqual(solve('165462', 60), 4)
        self.assertEqual(solve('238182', 5), -1)
        self.assertEqual(solve('99', 9), 2)

    def test_2523(self):
        solve = load_solution(2523)().closestPrimes
        self.assertEqual(solve(10, 19), [11, 13])
        self.assertEqual(solve(1, 3), [2, 3])
        self.assertEqual(solve(4, 6), [-1, -1])
        self.assertEqual(solve(1, 1), [-1, -1])

    def test_2525(self):
        solve = load_solution(2525)().categorizeBox
        self.assertEqual(solve(1000, 1000, 1000, 100), 'Both')
        self.assertEqual(solve(10000, 1, 1, 99), 'Bulky')
        self.assertEqual(solve(1, 2, 3, 100), 'Heavy')
        self.assertEqual(solve(1, 2, 3, 4), 'Neither')

    def test_2526(self):
        stream = load_solution(2526, 'DataStream')(4, 3)
        self.assertEqual([stream.consec(x) for x in [4, 4, 4, 3, 4, 4, 4, 4]],
                         [False, False, True, False, False, False, True, True])

    def test_2527(self):
        solve = load_solution(2527)().xorBeauty
        for nums in product(range(1, 4), repeat=3):
            expected = 0
            for a, b, c in product(nums, repeat=3):
                expected ^= (a | b) & c
            self.assertEqual(solve(nums), expected)

    def test_2528(self):
        solve = load_solution(2528)().maxPower
        for stations in product(range(3), repeat=4):
            for r in range(4):
                for k in range(3):
                    expected = 0
                    for additions in combinations_with_replacement(range(4), k):
                        upgraded = list(stations)
                        for i in additions:
                            upgraded[i] += 1
                        power = min(sum(upgraded[max(0, i-r):i+r+1]) for i in range(4))
                        expected = max(expected, power)
                    self.assertEqual(solve(stations, r, k), expected)

    def test_2529(self):
        solve = load_solution(2529)().maximumCount
        self.assertEqual(solve([-3, -2, -1, 0, 0, 1, 2]), 3)
        self.assertEqual(solve([0, 0]), 0)

    def test_2530(self):
        solve = load_solution(2530)().maxKelements
        self.assertEqual(solve([10, 10, 10, 10, 10], 5), 50)
        self.assertEqual(solve([1, 10, 3, 3, 3], 3), 17)
        self.assertEqual(solve([1], 5), 5)
