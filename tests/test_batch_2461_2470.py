from itertools import product
from math import lcm
import unittest

from tests.helpers import load_solution


class Batch2461To2470Tests(unittest.TestCase):
    def test_2461(self):
        solve = load_solution(2461)().maximumSubarraySum
        self.assertEqual(solve([1, 5, 4, 2, 9, 9, 9], 3), 15)
        self.assertEqual(solve([4, 4, 4], 3), 0)
        self.assertEqual(solve([4, 4, 9], 1), 9)

    def test_2462(self):
        solve = load_solution(2462)().totalCost
        for costs in product(range(1, 4), repeat=5):
            for size in range(1, 6):
                remaining = list(costs)
                answer = 0
                for k in range(1, 6):
                    indices = list(range(len(remaining)))
                    eligible = indices[:size] + indices[-size:]
                    index = min(eligible, key=lambda i: (remaining[i], i))
                    answer += remaining.pop(index)
                    self.assertEqual(solve(list(costs), k, size), answer)

    def test_2463(self):
        solve = load_solution(2463)().minimumTotalDistance
        self.assertEqual(solve([0, 4, 6], [[2, 2], [6, 2]]), 4)
        self.assertEqual(solve([1, -1], [[-2, 1], [2, 1], [0, 0]]), 2)
        self.assertEqual(solve([1, 2, 100], [[2, 1], [3, 2], [100, 1]]), 2)

    def test_2465(self):
        solve = load_solution(2465)().distinctAverages
        self.assertEqual(solve([4, 1, 4, 0, 3, 5]), 2)
        self.assertEqual(solve([1, 100]), 1)

    def test_2466(self):
        solve = load_solution(2466)().countGoodStrings
        self.assertEqual(solve(3, 3, 1, 1), 8)
        self.assertEqual(solve(2, 3, 1, 2), 5)

    def test_2467(self):
        solve = load_solution(2467)().mostProfitablePath
        self.assertEqual(solve([[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]), 6)
        self.assertEqual(solve([[0, 1]], 1, [-7280, 2350]), -7280)
        self.assertEqual(solve([[0, 1], [1, 2]], 2, [2, -4, 8]), 0)

    def test_2468(self):
        solve = load_solution(2468)().splitMessage
        for length in range(1, 120):
            for limit in range(4, 17):
                message = 'a' * length
                parts = solve(message, limit)
                expected = 0
                for count in range(1, length + 1):
                    sizes = [limit - len(f'<{i}/{count}>') for i in range(1, count + 1)]
                    if sizes[-1] > 0 and sum(sizes[:-1]) < length <= sum(sizes):
                        expected = count
                        break
                self.assertEqual(len(parts), expected)
                if parts:
                    rebuilt = []
                    for i, part in enumerate(parts, 1):
                        suffix = f'<{i}/{expected}>'
                        self.assertTrue(part.endswith(suffix))
                        self.assertLessEqual(len(part), limit)
                        if i != expected:
                            self.assertEqual(len(part), limit)
                        rebuilt.append(part[:-len(suffix)])
                    self.assertEqual(''.join(rebuilt), message)

    def test_2469(self):
        solve = load_solution(2469)().convertTemperature
        for actual, expected in zip(solve(36.5), [309.65, 97.7]):
            self.assertAlmostEqual(actual, expected)

    def test_2470(self):
        solve = load_solution(2470)().subarrayLCM
        for values in product(range(1, 5), repeat=4):
            for k in (1, 3, 4, 6, 12):
                expected = sum(lcm(*values[i:j]) == k for i in range(4) for j in range(i + 1, 5))
                self.assertEqual(solve(values, k), expected)
