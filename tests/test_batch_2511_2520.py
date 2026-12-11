from itertools import combinations, product
import unittest

from tests.helpers import load_solution


class Batch2511To2520Tests(unittest.TestCase):
    def test_2511(self):
        solve = load_solution(2511)().captureForts
        self.assertEqual(solve([1, 0, 0, -1, 0, 0, 0, 0, 1]), 4)
        self.assertEqual(solve([1, 0, 1]), 0)
        self.assertEqual(solve([0, -1, -1, 0, 1]), 1)

    def test_2512(self):
        solve = load_solution(2512)().topStudents
        self.assertEqual(solve(['smart'], ['bad'], ['bad smart', 'smart smart', 'smart smart'], [1, 9, 2], 2), [2, 9])

    def test_2513(self):
        solve = load_solution(2513)().minimizeSet
        for a, b, c, d in product(range(2, 5), range(2, 5), range(1, 4), range(1, 4)):
            for bound in range(1, 2 * (c + d) + 1):
                first = [value for value in range(1, bound + 1) if value % a]
                second = {value for value in range(1, bound + 1) if value % b}
                if any(len(second.difference(group)) >= d for group in combinations(first, c)):
                    self.assertEqual(solve(a, b, c, d), bound)
                    break
            else:
                self.fail('No assignment found')

    def test_2514(self):
        solve = load_solution(2514)().countAnagrams
        self.assertEqual(solve('too hot'), 18)
        self.assertEqual(solve('aa'), 1)
        self.assertEqual(solve('aabb ab abc'), 72)

    def test_2515(self):
        solve = load_solution(2515)().closestTarget
        self.assertEqual(solve(['x', 'a', 'b', 'c'], 'c', 0), 1)
        self.assertEqual(solve(['a'], 'a', 0), 0)
        self.assertEqual(solve(['a'], 'z', 0), -1)

    def test_2516(self):
        solve = load_solution(2516)().takeCharacters
        self.assertEqual(solve('aabaaaacaabc', 2), 8)
        self.assertEqual(solve('a', 1), -1)
        self.assertEqual(solve('a', 0), 0)

    def test_2517(self):
        solve = load_solution(2517)().maximumTastiness
        self.assertEqual(solve([13, 5, 1, 8, 21, 2], 3), 8)
        self.assertEqual(solve([5, 5, 5], 2), 0)
        self.assertEqual(solve([1, 5, 7], 3), 2)

    def test_2518(self):
        solve = load_solution(2518)().countPartitions
        for nums in product(range(1, 4), repeat=4):
            total = sum(nums)
            for k in (1, 2, 3, 4, 5):
                expected = sum(
                    k <= sum(value for i, value in enumerate(nums) if mask >> i & 1) <= total - k
                    for mask in range(1 << len(nums))
                )
                self.assertEqual(solve(nums, k), expected)

    def test_2520(self):
        solve = load_solution(2520)().countDigits
        self.assertEqual(solve(121), 2)
        self.assertEqual(solve(1248), 4)
        self.assertEqual(solve(1010), 2)
