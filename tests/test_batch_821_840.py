from collections import Counter, deque
import random
import unittest

from tests.helpers import load_solution


class Batch821To840Tests(unittest.TestCase):
    def test_821(self):
        solve = load_solution(821)().shortestToChar
        self.assertEqual(solve("loveleetcode", "e"), [3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0])
        self.assertEqual(solve("aaab", "b"), [3, 2, 1, 0])
        self.assertEqual(solve("a", "a"), [0])

    def test_822(self):
        solve = load_solution(822)().flipgame
        self.assertEqual(solve([1, 2, 4, 4, 7], [1, 3, 4, 1, 3]), 2)
        self.assertEqual(solve([1], [1]), 0)
        self.assertEqual(solve([4], [2]), 2)

    def test_823(self):
        solve = load_solution(823)().numFactoredBinaryTrees
        self.assertEqual(solve([2, 4]), 3)
        self.assertEqual(solve([10, 2, 5, 4]), 7)
        self.assertEqual(solve([2, 4, 8]), 8)
        self.assertEqual(solve([17]), 1)

    def test_824(self):
        solve = load_solution(824)().toGoatLatin
        self.assertEqual(solve("I speak Goat Latin"), "Imaa peaksmaaa oatGmaaaa atinLmaaaaa")
        self.assertEqual(solve("a B"), "amaa Bmaaa")

    def test_825(self):
        solve = load_solution(825)().numFriendRequests
        self.assertEqual(solve([16, 16]), 2)
        self.assertEqual(solve([16, 17, 18]), 2)
        self.assertEqual(solve([20, 30, 100, 110, 120]), 3)
        self.assertEqual(solve([14] * 100), 0)
        self.assertEqual(solve([120] * 20_000), 20_000 * 19_999)

    def test_826(self):
        solve = load_solution(826)().maxProfitAssignment
        self.assertEqual(solve([2, 4, 6, 8, 10], [10, 20, 30, 40, 50], [4, 5, 6, 7]), 100)
        self.assertEqual(solve([85, 47, 57], [24, 66, 99], [40, 25, 25]), 0)
        self.assertEqual(solve([2, 2, 3], [3, 6, 1], [2, 3]), 12)

    def test_827(self):
        solve = load_solution(827)().largestIsland
        self.assertEqual(solve([[1, 0], [0, 1]]), 3)
        self.assertEqual(solve([[1, 1], [1, 0]]), 4)
        self.assertEqual(solve([[0]]), 1)
        self.assertEqual(solve([[1] * 500 for _ in range(500)]), 250_000)

    def test_828(self):
        solve = load_solution(828)().uniqueLetterString
        self.assertEqual(solve("ABC"), 10)
        self.assertEqual(solve("ABA"), 8)
        self.assertEqual(solve("LEETCODE"), 92)
        self.assertEqual(solve("A" * 100_000), 100_000)

    def test_829(self):
        solve = load_solution(829)().consecutiveNumbersSum
        self.assertEqual([solve(n) for n in [1, 5, 9, 15, 16]], [1, 2, 3, 4, 1])
        self.assertEqual(solve(2**29), 1)

    def test_830(self):
        solve = load_solution(830)().largeGroupPositions
        self.assertEqual(solve("abbxxxxzzy"), [[3, 6]])
        self.assertEqual(solve("abcdddeeeeaabbbcd"), [[3, 5], [6, 9], [12, 14]])
        self.assertEqual(solve("aaa"), [[0, 2]])
        self.assertEqual(solve("abc"), [])

    def test_831(self):
        solve = load_solution(831)().maskPII
        self.assertEqual(solve("AB@Example.com"), "a*****b@example.com")
        self.assertEqual(solve("(202)555-0101"), "***-***-0101")
        self.assertEqual(solve("+123 (202)555-0101"), "+***-***-***-0101")

    def test_832(self):
        solve = load_solution(832)().flipAndInvertImage
        self.assertEqual(solve([[1, 1, 0], [1, 0, 1], [0, 0, 0]]), [[1, 0, 0], [0, 1, 0], [1, 1, 1]])
        self.assertEqual(solve([[1]]), [[0]])

    def test_833(self):
        solve = load_solution(833)().findReplaceString
        self.assertEqual(solve("abcd", [0, 2], ["a", "cd"], ["eee", "ffff"]), "eeebffff")
        self.assertEqual(solve("abcd", [0, 2], ["ab", "ec"], ["eee", "ffff"]), "eeecd")
        self.assertEqual(solve("abcdef", [4, 0, 2], ["ef", "ab", "cd"], ["x", "y", "z"]), "yzx")
        self.assertEqual(solve("a", [0], ["aa"], ["b"]), "a")

    def test_834(self):
        solve = load_solution(834)().sumOfDistancesInTree
        self.assertEqual(solve(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]]), [8, 12, 6, 10, 10, 10])
        self.assertEqual(solve(1, []), [0])
        n = 30_000
        result = solve(n, [[i, i + 1] for i in range(n - 1)])
        self.assertEqual(result[0], n * (n - 1) // 2)
        self.assertEqual(result[-1], result[0])
        self.assertEqual(result[n // 2], (n // 2) ** 2)

    def test_835(self):
        solve = load_solution(835)().largestOverlap
        self.assertEqual(solve([[1, 1, 0], [0, 1, 0], [0, 1, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]), 3)
        self.assertEqual(solve([[1]], [[1]]), 1)
        self.assertEqual(solve([[0]], [[1]]), 0)

    def test_836(self):
        solve = load_solution(836)().isRectangleOverlap
        self.assertTrue(solve([0, 0, 2, 2], [1, 1, 3, 3]))
        self.assertFalse(solve([0, 0, 1, 1], [1, 0, 2, 1]))
        self.assertFalse(solve([0, 0, 1, 1], [1, 1, 2, 2]))
        self.assertTrue(solve([-3, -3, 3, 3], [-1, -1, 1, 1]))

    def test_837(self):
        solve = load_solution(837)().new21Game
        self.assertAlmostEqual(solve(10, 1, 10), 1.0)
        self.assertAlmostEqual(solve(6, 1, 10), 0.6)
        self.assertAlmostEqual(solve(21, 17, 10), 0.73278, places=5)
        self.assertEqual(solve(0, 0, 1), 1.0)

    def test_838(self):
        solve = load_solution(838)().pushDominoes
        self.assertEqual(solve("RR.L"), "RR.L")
        self.assertEqual(solve(".L.R...LR..L.."), "LL.RR.LLRRLL..")
        self.assertEqual(solve("R....L"), "RRRLLL")
        self.assertEqual(solve("L...R"), "L...R")
        self.assertEqual(solve("R" + "." * 99_999), "R" * 100_000)

    def test_839(self):
        solve = load_solution(839)().numSimilarGroups
        self.assertEqual(solve(["tars", "rats", "arts", "star"]), 2)
        self.assertEqual(solve(["omv", "ovm"]), 1)
        self.assertEqual(solve(["abc", "abc", "bca"]), 2)

    def test_840(self):
        solve = load_solution(840)().numMagicSquaresInside
        self.assertEqual(solve([[4, 3, 8, 4], [9, 5, 1, 9], [2, 7, 6, 2]]), 1)
        self.assertEqual(solve([[5, 5, 5]] * 3), 0)
        self.assertEqual(solve([[8]]), 0)


class Differential821To840Tests(unittest.TestCase):
    def test_825_against_all_pairs(self):
        solve = load_solution(825)().numFriendRequests
        rng = random.Random(825)
        for _ in range(200):
            ages = [rng.randint(1, 120) for _ in range(rng.randint(1, 30))]
            expected = sum(
                2 * b > a + 14 and b <= a and not (b > 100 and a < 100)
                for i, a in enumerate(ages) for j, b in enumerate(ages) if i != j
            )
            self.assertEqual(solve(ages), expected, ages)

    def test_827_against_every_flip(self):
        solve = load_solution(827)().largestIsland
        rng = random.Random(827)

        def largest(grid):
            n = len(grid)
            seen = set()
            answer = 0
            for i in range(n):
                for j in range(n):
                    if not grid[i][j] or (i, j) in seen:
                        continue
                    seen.add((i, j))
                    queue = deque([(i, j)])
                    size = 0
                    while queue:
                        r, c = queue.popleft()
                        size += 1
                        for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                            if 0 <= x < n and 0 <= y < n and grid[x][y] and (x, y) not in seen:
                                seen.add((x, y))
                                queue.append((x, y))
                    answer = max(answer, size)
            return answer

        for _ in range(100):
            n = rng.randrange(1, 6)
            grid = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
            expected = largest(grid)
            for r in range(n):
                for c in range(n):
                    if grid[r][c] == 0:
                        grid[r][c] = 1
                        expected = max(expected, largest(grid))
                        grid[r][c] = 0
            self.assertEqual(solve(grid), expected, grid)

    def test_828_against_substrings(self):
        solve = load_solution(828)().uniqueLetterString
        rng = random.Random(828)
        for _ in range(200):
            s = "".join(rng.choices("ABCD", k=rng.randint(1, 15)))
            expected = sum(
                sum(count == 1 for count in Counter(s[i:j]).values())
                for i in range(len(s)) for j in range(i + 1, len(s) + 1)
            )
            self.assertEqual(solve(s), expected, s)

    def test_834_against_bfs_from_every_node(self):
        solve = load_solution(834)().sumOfDistancesInTree
        rng = random.Random(834)
        for _ in range(100):
            n = rng.randrange(1, 25)
            edges = [[rng.randrange(i), i] for i in range(1, n)]
            graph = [[] for _ in range(n)]
            for u, v in edges:
                graph[u].append(v)
                graph[v].append(u)

            def distances(start):
                seen = {start}
                queue = deque([(start, 0)])
                total = 0
                while queue:
                    u, d = queue.popleft()
                    total += d
                    for v in graph[u]:
                        if v not in seen:
                            seen.add(v)
                            queue.append((v, d + 1))
                return total

            self.assertEqual(solve(n, edges), [distances(i) for i in range(n)])

    def test_837_against_direct_probability_dp(self):
        solve = load_solution(837)().new21Game
        for k in range(0, 12):
            for max_pts in range(1, 8):
                dp = [0.0] * (k + max_pts + 1)
                dp[0] = 1.0
                for i in range(k):
                    for gain in range(1, max_pts + 1):
                        dp[i + gain] += dp[i] / max_pts
                for n in range(k, k + max_pts + 1):
                    self.assertAlmostEqual(solve(n, k, max_pts), sum(dp[k:n + 1]), places=10)

    def test_838_against_synchronous_simulation(self):
        solve = load_solution(838)().pushDominoes
        rng = random.Random(838)
        for _ in range(150):
            original = "".join(rng.choices(".LR", k=rng.randint(1, 25)))
            state = original
            while True:
                nxt = list(state)
                for i, char in enumerate(state):
                    if char != ".":
                        continue
                    rightward = i > 0 and state[i - 1] == "R"
                    leftward = i + 1 < len(state) and state[i + 1] == "L"
                    if rightward != leftward:
                        nxt[i] = "R" if rightward else "L"
                nxt = "".join(nxt)
                if nxt == state:
                    break
                state = nxt
            self.assertEqual(solve(original), state, original)


if __name__ == "__main__":
    unittest.main()
