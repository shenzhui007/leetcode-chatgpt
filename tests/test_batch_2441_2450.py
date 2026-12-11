from itertools import product
import unittest

from tests.helpers import load_solution


class Batch2441To2450Tests(unittest.TestCase):
    def test_2441(self):
        solve = load_solution(2441)().findMaxK
        self.assertEqual(solve([-1, 10, 6, 7, -7, 1]), 7)
        self.assertEqual(solve([-10, 8, 6, 7, -2, -3]), -1)

    def test_2442(self):
        solve = load_solution(2442)().countDistinctIntegers
        self.assertEqual(solve([1, 13, 10, 12, 31]), 6)
        self.assertEqual(solve([1, 10, 100]), 3)

    def test_2443(self):
        solve = load_solution(2443)().sumOfNumberAndReverse
        self.assertTrue(solve(0))
        self.assertTrue(solve(443))
        self.assertFalse(solve(63))

    def test_2444(self):
        solve = load_solution(2444)().countSubarrays
        for values in product(range(1, 5), repeat=4):
            for low, high in [(1, 3), (2, 4), (3, 3)]:
                expected = sum(
                    (min(values[i:j]), max(values[i:j])) == (low, high)
                    for i in range(4)
                    for j in range(i + 1, 5)
                )
                self.assertEqual(solve(values, low, high), expected)

    def test_2446(self):
        solve = load_solution(2446)().haveConflict
        self.assertTrue(solve(['01:15', '02:00'], ['02:00', '03:00']))
        self.assertFalse(solve(['10:00', '11:00'], ['11:01', '12:00']))

    def test_2447(self):
        solve = load_solution(2447)().subarrayGCD
        self.assertEqual(solve([9, 3, 1, 2, 6, 3], 3), 4)
        self.assertEqual(solve([6, 10, 15], 1), 1)
        self.assertEqual(solve([4, 4, 4], 4), 6)

    def test_2448(self):
        solve = load_solution(2448)().minCost
        for values in product(range(1, 5), repeat=3):
            for weights in [(1, 1, 1), (1, 10, 2), (3, 2, 5)]:
                expected = min(sum(w * abs(v - x) for v, w in zip(values, weights)) for x in range(1, 5))
                self.assertEqual(solve(values, weights), expected)

    def test_2449(self):
        solve = load_solution(2449)().makeSimilar
        self.assertEqual(solve([8, 12, 6], [2, 14, 10]), 2)
        self.assertEqual(solve([1, 2, 5], [4, 1, 3]), 1)
        self.assertEqual(solve([1, 2, 1], [2, 1, 1]), 0)
