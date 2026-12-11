from collections import deque
from functools import lru_cache
from itertools import combinations, product
import random
import unittest

from tests.helpers import TreeNode, linked_list, load_solution, tree_values


class BatchTests(unittest.TestCase):
    def test_792(self):
        solve = load_solution(792)().numMatchingSubseq
        self.assertEqual(solve("abcde", ["a", "bb", "acd", "ace"]), 3)
        self.assertEqual(solve("aaa", ["aa", "aa", "aaaa", "b"]), 2)

    def test_801(self):
        solve = load_solution(801)().minSwap
        self.assertEqual(solve([1, 3, 5, 4], [1, 2, 3, 7]), 1)
        self.assertEqual(solve([0, 3, 5, 8, 9], [2, 1, 4, 6, 9]), 1)
        self.assertEqual(solve(list(range(100_000)), list(range(100_000))), 0)

    def test_802(self):
        solve = load_solution(802)().eventualSafeNodes
        self.assertEqual(solve([[1, 2], [2, 3], [5], [0], [5], [], []]), [2, 4, 5, 6])
        self.assertEqual(solve([[0], [], [1], [0, 2]]), [1, 2])
        self.assertEqual(solve([[i + 1] for i in range(9999)] + [[]]), list(range(10_000)))

    def test_803(self):
        solve = load_solution(803)().hitBricks
        self.assertEqual(solve([[1, 0, 0, 0], [1, 1, 1, 0]], [[1, 0]]), [2])
        self.assertEqual(solve([[1, 0, 0, 0], [1, 1, 0, 0]], [[1, 1], [1, 0]]), [0, 0])
        self.assertEqual(solve([[1], [1], [1]], [[0, 0], [1, 0]]), [2, 0])
        self.assertEqual(solve([[0], [0]], [[0, 0], [1, 0]]), [0, 0])
        self.assertEqual(solve([[1] * 200 for _ in range(200)], [[0, j] for j in range(200)]),
                         [0] * 199 + [39_800])

    def test_804(self):
        solve = load_solution(804)().uniqueMorseRepresentations
        self.assertEqual(solve(["gin", "zen", "gig", "msg"]), 2)
        self.assertEqual(solve(["a", "a"]), 1)

    def test_805(self):
        solve = load_solution(805)().splitArraySameAverage
        self.assertTrue(solve(list(range(1, 9))))
        self.assertFalse(solve([3, 1]))
        self.assertFalse(solve([0]))
        self.assertTrue(solve([0, 0]))
        self.assertTrue(solve([0, 10_000] * 15))

    def test_806(self):
        solve = load_solution(806)().numberOfLines
        self.assertEqual(solve([10] * 26, "abcdefghijklmnopqrstuvwxyz"), [3, 60])
        self.assertEqual(solve([10] * 26, "a" * 10), [1, 100])
        self.assertEqual(solve([10] * 26, "a" * 11), [2, 10])

    def test_807(self):
        solve = load_solution(807)().maxIncreaseKeepingSkyline
        self.assertEqual(solve([[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]]), 35)
        self.assertEqual(solve([[0, 0], [0, 0]]), 0)

    def test_808(self):
        solve = load_solution(808)().soupServings
        self.assertAlmostEqual(solve(0), 0.5)
        self.assertAlmostEqual(solve(1), 0.625)
        self.assertAlmostEqual(solve(50), 0.625)
        self.assertAlmostEqual(solve(100), 0.71875)
        self.assertLess(1 - solve(4999), 1e-5)
        self.assertEqual(solve(10**9), 1.0)

    def test_809(self):
        solve = load_solution(809)().expressiveWords
        self.assertEqual(solve("heeellooo", ["hello", "hi", "helo"]), 1)
        self.assertEqual(solve("zzzzzyyyyy", ["zzyy", "zy", "zyy"]), 3)
        self.assertEqual(solve("aa", ["a", "aa", "aaa"]), 1)

    def test_810(self):
        solve = load_solution(810)().xorGame
        self.assertFalse(solve([1, 1, 2]))
        self.assertTrue(solve([0, 1]))
        self.assertTrue(solve([1, 2, 3]))
        self.assertTrue(solve([0]))
        self.assertFalse(solve([1]))

    def test_811(self):
        solve = load_solution(811)().subdomainVisits
        self.assertCountEqual(
            solve(["900 example.test.com", "50 test.com"]),
            ["900 example.test.com", "950 test.com", "950 com"],
        )

    def test_812(self):
        solve = load_solution(812)().largestTriangleArea
        self.assertAlmostEqual(solve([[0, 0], [0, 1], [1, 0], [0, 2], [2, 0]]), 2)
        self.assertAlmostEqual(solve([[0, 0], [1, 1], [2, 2]]), 0)
        self.assertAlmostEqual(solve([[-1, 0], [0, 0], [0, 1]]), 0.5)

    def test_813(self):
        solve = load_solution(813)().largestSumOfAverages
        self.assertAlmostEqual(solve([9, 1, 2, 3, 9], 3), 20)
        self.assertAlmostEqual(solve([1, 2, 3, 4, 5, 6, 7], 4), 20.5)
        self.assertAlmostEqual(solve([1, 3], 1), 2)
        self.assertAlmostEqual(solve([1, 3], 2), 4)

    def test_814(self):
        solve = load_solution(814)().pruneTree
        tree = TreeNode(1, None, TreeNode(0, TreeNode(0), TreeNode(1)))
        self.assertEqual(tree_values(solve(tree)), (1, None, (0, None, (1, None, None))))
        self.assertIsNone(solve(TreeNode(0, TreeNode(0))))
        self.assertEqual(tree_values(solve(TreeNode(0, TreeNode(1)))), (0, (1, None, None), None))

    def test_815(self):
        solve = load_solution(815)().numBusesToDestination
        self.assertEqual(solve([[1, 2, 7], [3, 6, 7]], 1, 6), 2)
        self.assertEqual(solve([[1, 2], [3, 4]], 1, 4), -1)
        self.assertEqual(solve([[1, 2]], 5, 5), 0)
        self.assertEqual(solve([[1, 2]], 5, 1), -1)
        self.assertEqual(solve([[1, 2], [2, 3], [3, 4]], 1, 4), 3)

    def test_816(self):
        solve = load_solution(816)().ambiguousCoordinates
        self.assertCountEqual(solve("(123)"), ["(1, 2.3)", "(1, 23)", "(1.2, 3)", "(12, 3)"])
        self.assertCountEqual(solve("(00011)"), ["(0, 0.011)", "(0.001, 1)"])
        self.assertCountEqual(solve("(10)"), ["(1, 0)"])

    def test_817(self):
        solve = load_solution(817)().numComponents
        self.assertEqual(solve(linked_list([0, 1, 2, 3]), [0, 1, 3]), 2)
        self.assertEqual(solve(linked_list([0, 1, 2]), [0, 1, 2]), 1)
        self.assertEqual(solve(linked_list([0, 1, 2]), [1]), 1)

    def test_818(self):
        solve = load_solution(818)().racecar
        self.assertEqual(solve(1), 1)
        self.assertEqual(solve(3), 2)
        self.assertEqual(solve(6), 5)
        self.assertEqual(solve(8191), 13)

    def test_819(self):
        solve = load_solution(819)().mostCommonWord
        self.assertEqual(solve("Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"]), "ball")
        self.assertEqual(solve("pear!Apple,apple.", []), "apple")

    def test_820(self):
        solve = load_solution(820)().minimumLengthEncoding
        self.assertEqual(solve(["time", "me", "bell"]), 10)
        self.assertEqual(solve(["a", "a", "ba", "cba"]), 4)
        self.assertEqual(solve(["ab", "a"]), 5)


class DifferentialTests(unittest.TestCase):
    """Independent, small-input oracles for algorithms with subtle invariants."""

    def test_792_against_direct_scan(self):
        rng = random.Random(792)
        solve = load_solution(792)().numMatchingSubseq
        for _ in range(100):
            s = "".join(rng.choices("abc", k=rng.randrange(1, 20)))
            words = ["".join(rng.choices("abc", k=rng.randrange(1, 9))) for _ in range(20)]
            def is_subsequence(word):
                stream = iter(s)
                return all(char in stream for char in word)
            self.assertEqual(solve(s, words), sum(map(is_subsequence, words)))

    def test_801_against_exhaustive_swaps(self):
        rng = random.Random(801)
        solve = load_solution(801)().minSwap
        for _ in range(100):
            n = rng.randrange(2, 9)
            a = sorted(rng.sample(range(20), n))
            b = sorted(rng.sample(range(20), n))
            for i in range(n):
                if rng.randrange(2):
                    a[i], b[i] = b[i], a[i]
            best = n
            for mask in product((0, 1), repeat=n):
                x = [b[i] if mask[i] else a[i] for i in range(n)]
                y = [a[i] if mask[i] else b[i] for i in range(n)]
                if all(x[i] > x[i - 1] and y[i] > y[i - 1] for i in range(1, n)):
                    best = min(best, sum(mask))
            self.assertEqual(solve(a, b), best, (a, b))

    def test_803_against_forward_simulation(self):
        rng = random.Random(803)
        solve = load_solution(803)().hitBricks

        def stable(board):
            m, n = len(board), len(board[0])
            reached = {(0, c) for c in range(n) if board[0][c]}
            queue = deque(reached)
            while queue:
                r, c = queue.popleft()
                for x, y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= x < m and 0 <= y < n and board[x][y] and (x, y) not in reached:
                        reached.add((x, y))
                        queue.append((x, y))
            return reached

        for _ in range(150):
            m, n = rng.randrange(1, 6), rng.randrange(1, 6)
            board = [[rng.randrange(2) for _ in range(n)] for _ in range(m)]
            connected = stable(board)
            # Start with a stable board to model forward falling unambiguously.
            board = [[int((r, c) in connected) for c in range(n)] for r in range(m)]
            hits = rng.sample(list(product(range(m), range(n))), rng.randrange(1, m * n + 1))
            current = [row[:] for row in board]
            expected = []
            for r, c in hits:
                if current[r][c] == 0:
                    expected.append(0)
                    continue
                current[r][c] = 0
                before_collapse = sum(map(sum, current))
                connected = stable(current)
                expected.append(before_collapse - len(connected))
                current = [[int((x, y) in connected) for y in range(n)] for x in range(m)]
            self.assertEqual(solve(board, hits), expected, (board, hits))

    def test_805_against_subsets(self):
        rng = random.Random(805)
        solve = load_solution(805)().splitArraySameAverage
        for _ in range(150):
            nums = [rng.randrange(12) for _ in range(rng.randrange(1, 11))]
            expected = any(
                sum(subset) * len(nums) == sum(nums) * k
                for k in range(1, len(nums))
                for subset in combinations(nums, k)
            )
            self.assertEqual(solve(nums), expected, nums)

    def test_810_against_minimax(self):
        solve = load_solution(810)().xorGame

        @lru_cache(None)
        def win(state):
            xor = 0
            for value in state:
                xor ^= value
            if xor == 0:
                return True
            return any(
                xor ^ value and not win(state[:i] + state[i + 1:])
                for i, value in enumerate(state)
            )

        for length in range(1, 7):
            for state in product(range(3), repeat=length):
                self.assertEqual(solve(list(state)), win(state), state)

    def test_818_against_breadth_first_search(self):
        solve = load_solution(818)().racecar

        def shortest(target):
            queue = deque([(0, 1, 0)])
            seen = {(0, 1)}
            while queue:
                pos, speed, steps = queue.popleft()
                if pos == target:
                    return steps
                for next_pos, next_speed in ((pos + speed, speed * 2),
                                            (pos, -1 if speed > 0 else 1)):
                    state = (next_pos, next_speed)
                    # Bound only the small-input oracle's search space.
                    if abs(next_pos) <= 4 * target and abs(next_speed) <= 8 * target and state not in seen:
                        seen.add(state)
                        queue.append((next_pos, next_speed, steps + 1))

        for target in range(1, 101):
            self.assertEqual(solve(target), shortest(target), target)


if __name__ == "__main__":
    unittest.main()
