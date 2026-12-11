from functools import lru_cache
from itertools import product
import unittest

from tests.helpers import load_solution


class Batch2431To2440Tests(unittest.TestCase):
    def test_2432(self):
        solve = load_solution(2432)().hardestWorker
        self.assertEqual(solve(10, [[0, 3], [2, 5], [0, 9], [1, 15]]), 1)
        self.assertEqual(solve(3, [[2, 5], [0, 10]]), 0)

    def test_2433(self):
        solve = load_solution(2433)().findArray
        self.assertEqual(solve([5, 2, 0, 3, 1]), [5, 7, 2, 3, 2])
        self.assertEqual(solve([13]), [13])

    def test_2434(self):
        solve = load_solution(2434)().robotWithString

        @lru_cache(None)
        def brute(unread, stack):
            options = []
            if unread:
                options.append(brute(unread[1:], stack + unread[0]))
            if stack:
                options.append(stack[-1] + brute(unread, stack[:-1]))
            return min(options, default='')

        for chars in product('abc', repeat=6):
            s = ''.join(chars)
            self.assertEqual(solve(s), brute(s, ''))

    def test_2435(self):
        solve = load_solution(2435)().numberOfPaths
        self.assertEqual(solve([[5, 2, 4], [3, 0, 5], [0, 7, 2]], 3), 2)
        self.assertEqual(solve([[0, 0]], 5), 1)
        self.assertEqual(solve([[1], [2], [4]], 3), 0)
        self.assertEqual(solve([[0] * 3 for _ in range(3)], 1), 6)

    def test_2437(self):
        solve = load_solution(2437)().countTime
        self.assertEqual(solve('?5:00'), 2)
        self.assertEqual(solve('2?:?5'), 24)
        self.assertEqual(solve('??:??'), 1440)

    def test_2438(self):
        solve = load_solution(2438)().productQueries
        self.assertEqual(solve(15, [[0, 1], [2, 2], [0, 3]]), [2, 4, 64])
        self.assertEqual(solve(2**29 + 2**28, [[0, 1]]), [pow(2, 57, 10**9 + 7)])

    def test_2439(self):
        solve = load_solution(2439)().minimizeArrayValue
        self.assertEqual(solve([3, 7, 1, 6]), 5)
        self.assertEqual(solve([10, 1]), 10)
        self.assertEqual(solve([0, 0, 7]), 3)

    def test_2440(self):
        solve = load_solution(2440)().componentValue
        self.assertEqual(solve([6, 2, 2, 2, 6], [[0, 1], [1, 2], [1, 3], [3, 4]]), 2)
        self.assertEqual(solve([2], []), 0)
        self.assertEqual(solve([1, 1, 2], [[0, 1], [0, 2]]), 1)
        self.assertEqual(solve([2, 1, 1], [[0, 1], [0, 2]]), 0)
        self.assertEqual(solve([5] * 2000, [[i - 1, i] for i in range(1, 2000)]), 1999)
