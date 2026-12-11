from heapq import heappop, heappush
from itertools import product
import unittest

from tests.helpers import load_solution


class Batch2491To2500Tests(unittest.TestCase):
    def test_2491(self):
        solve = load_solution(2491)().dividePlayers
        self.assertEqual(solve([3, 2, 5, 1, 3, 4]), 22)
        self.assertEqual(solve([1, 1, 2, 3]), -1)

    def test_2492(self):
        solve = load_solution(2492)().minScore
        self.assertEqual(solve(5, [[1, 2, 7], [2, 5, 4], [3, 4, 1]]), 4)
        self.assertEqual(solve(4, [[1, 2, 9], [2, 3, 1], [2, 4, 5]]), 1)

    def test_2493(self):
        solve = load_solution(2493)().magnificentSets
        self.assertEqual(solve(6, [[1, 2], [1, 4], [1, 5], [2, 6], [2, 3], [4, 6]]), 4)
        self.assertEqual(solve(3, [[1, 2], [2, 3], [3, 1]]), -1)
        self.assertEqual(solve(4, [[1, 2]]), 4)

    def test_2496(self):
        solve = load_solution(2496)().maximumValue
        self.assertEqual(solve(['alic3', 'bob', '3', '4', '00000']), 5)
        self.assertEqual(solve(['02', '0010', '0']), 10)

    def test_2497(self):
        solve = load_solution(2497)().maxStarSum
        self.assertEqual(solve([1, 2, 3, 4, 10, -10, -20], [[0, 1], [1, 2], [1, 3], [3, 4], [3, 5], [3, 6]], 2), 16)
        self.assertEqual(solve([-5, -3], [[0, 1]], 1), -3)
        self.assertEqual(solve([5, 9], [[0, 1]], 0), 9)

    def test_2498(self):
        solve = load_solution(2498)().maxJump
        self.assertEqual(solve([0, 2, 5, 6, 7]), 5)
        self.assertEqual(solve([0, 3, 9]), 9)
        self.assertEqual(solve([0, 1]), 1)

    def test_2499(self):
        solve = load_solution(2499)().minimumTotalCost

        def brute(a, b):
            queue = [(0, a)]
            visited = set()
            while queue:
                cost, state = heappop(queue)
                if state in visited:
                    continue
                visited.add(state)
                if all(x != y for x, y in zip(state, b)):
                    return cost
                for i in range(len(state)):
                    for j in range(i + 1, len(state)):
                        if state[i] != state[j]:
                            next_state = list(state)
                            next_state[i], next_state[j] = next_state[j], next_state[i]
                            heappush(queue, (cost + i + j, tuple(next_state)))
            return -1

        for a in product(range(1, 4), repeat=3):
            for b in product(range(1, 4), repeat=3):
                self.assertEqual(solve(a, b), brute(a, b))
        self.assertEqual(solve([2, 2, 2, 3, 4], [2, 2, 3, 4, 1]), 8)

    def test_2500(self):
        solve = load_solution(2500)().deleteGreatestValue
        self.assertEqual(solve([[1, 2, 4], [3, 3, 1]]), 8)
        self.assertEqual(solve([[10]]), 10)
