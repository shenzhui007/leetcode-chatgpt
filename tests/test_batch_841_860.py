from collections import deque
from itertools import combinations, product
import random
import unittest

from tests.helpers import load_solution


class SimulatedMaster:
    """The public six-character matching contract of problem 843."""

    def __init__(self, words, secret, allowed=10):
        self.words = set(words)
        self.secret = secret
        self.allowed = allowed
        self.calls = 0
        self.solved = False

    def guess(self, word):
        self.calls += 1
        if self.calls > self.allowed:
            raise AssertionError("guess budget exceeded")
        if word not in self.words:
            return -1
        self.solved |= word == self.secret
        return sum(a == b for a, b in zip(word, self.secret))


class Batch841To860Tests(unittest.TestCase):
    def test_841(self):
        solve = load_solution(841)().canVisitAllRooms
        self.assertTrue(solve([[1], [2], [3], []]))
        self.assertFalse(solve([[1, 3], [3, 0, 1], [2], [0]]))
        self.assertTrue(solve([[i+1] for i in range(999)] + [[]]))

    def test_842(self):
        solve = load_solution(842)().splitIntoFibonacci
        for digits in ("1101111", "123456579", "0000", "011235"):
            seq = solve(digits)
            self.assertGreaterEqual(len(seq), 3)
            self.assertEqual("".join(map(str, seq)), digits)
            self.assertTrue(all(0 <= v < 2**31 for v in seq))
            self.assertTrue(all(seq[i] + seq[i+1] == seq[i+2] for i in range(len(seq)-2)))
        self.assertEqual(solve("112358130"), [])
        self.assertEqual(solve("0123"), [])
        self.assertEqual(solve("0" * 200), [0] * 200)

    def test_843(self):
        solve = load_solution(843)().findSecretWord
        words = ["acckzz", "ccbazz", "eiowzz", "abcczz"]
        for secret in words:
            master = SimulatedMaster(words, secret)
            solve(words, master)
            self.assertTrue(master.solved)
        master = SimulatedMaster(["aaaaaa"], "aaaaaa")
        solve(["aaaaaa"], master)
        self.assertEqual(master.calls, 1)

    def test_844(self):
        solve = load_solution(844)().backspaceCompare
        self.assertTrue(solve("ab#c", "ad#c"))
        self.assertTrue(solve("ab##", "c#d#"))
        self.assertFalse(solve("a#c", "b"))
        self.assertTrue(solve("###a", "a"))
        self.assertFalse(solve("a", "a#"))

    def test_845(self):
        solve = load_solution(845)().longestMountain
        self.assertEqual(solve([2, 1, 4, 7, 3, 2, 5]), 5)
        self.assertEqual(solve([2, 2, 2]), 0)
        self.assertEqual(solve([1, 2, 1, 2, 3, 1]), 4)
        self.assertEqual(solve([1, 2, 2, 1]), 0)
        self.assertEqual(solve(list(range(5001)) + list(range(4999, 0, -1))), 10_000)

    def test_846(self):
        solve = load_solution(846)().isNStraightHand
        self.assertTrue(solve([1, 2, 3, 6, 2, 3, 4, 7, 8], 3))
        self.assertFalse(solve([1, 2, 3, 4, 5], 4))
        self.assertFalse(solve([1, 1, 2, 3, 3, 4], 3))
        self.assertTrue(solve([0, 0, 1, 1], 2))

    def test_847(self):
        solve = load_solution(847)().shortestPathLength
        self.assertEqual(solve([[1, 2, 3], [0], [0], [0]]), 4)
        self.assertEqual(solve([[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]]), 4)
        self.assertEqual(solve([[]]), 0)
        self.assertEqual(solve([[i for i in range(12) if i != j] for j in range(12)]), 11)

    def test_848(self):
        solve = load_solution(848)().shiftingLetters
        self.assertEqual(solve("abc", [3, 5, 9]), "rpl")
        self.assertEqual(solve("aaa", [1, 2, 3]), "gfd")
        self.assertEqual(solve("z", [1]), "a")
        self.assertEqual(solve("a" * 100_000, [26] * 100_000), "a" * 100_000)

    def test_849(self):
        solve = load_solution(849)().maxDistToClosest
        self.assertEqual(solve([1, 0, 0, 0, 1, 0, 1]), 2)
        self.assertEqual(solve([1, 0, 0, 0]), 3)
        self.assertEqual(solve([0, 0, 1]), 2)
        self.assertEqual(solve([1, 0, 1]), 1)

    def test_850(self):
        solve = load_solution(850)().rectangleArea
        self.assertEqual(solve([[0, 0, 2, 2], [1, 0, 2, 3], [1, 0, 3, 1]]), 6)
        self.assertEqual(solve([[0, 0, 10**9, 10**9]]), 49)
        self.assertEqual(solve([[0, 0, 2, 2], [0, 0, 2, 2]]), 4)
        self.assertEqual(solve([[0, 0, 1, 1], [1, 1, 2, 2]]), 2)

    def test_851(self):
        solve = load_solution(851)().loudAndRich
        self.assertEqual(solve([[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]],
                               [3, 2, 5, 4, 6, 1, 7, 0]), [5, 5, 2, 5, 4, 5, 6, 7])
        self.assertEqual(solve([], [0]), [0])
        self.assertEqual(solve([[0, 1], [1, 2]], [2, 0, 1]), [0, 1, 1])

    def test_852(self):
        solve = load_solution(852)().peakIndexInMountainArray
        self.assertEqual(solve([0, 1, 0]), 1)
        self.assertEqual(solve([0, 10, 5, 2]), 1)
        self.assertEqual(solve(list(range(99_999)) + [0]), 99_998)

    def test_853(self):
        solve = load_solution(853)().carFleet
        self.assertEqual(solve(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3)
        self.assertEqual(solve(100, [0, 2, 4], [4, 2, 1]), 1)
        self.assertEqual(solve(10, [6, 0], [2, 5]), 1)
        self.assertEqual(solve(10, [3], [3]), 1)

    def test_854(self):
        solve = load_solution(854)().kSimilarity
        self.assertEqual(solve("ab", "ba"), 1)
        self.assertEqual(solve("abc", "bca"), 2)
        self.assertEqual(solve("aabb", "bbaa"), 2)
        self.assertEqual(solve("abcdef", "abcdef"), 0)
        self.assertEqual(solve("a" * 10 + "b" * 10, "b" * 10 + "a" * 10), 10)

    def test_855(self):
        room = load_solution(855, "ExamRoom")(10)
        self.assertEqual([room.seat() for _ in range(4)], [0, 9, 4, 2])
        room.leave(4)
        self.assertEqual(room.seat(), 5)
        room = load_solution(855, "ExamRoom")(1)
        self.assertEqual(room.seat(), 0)
        room.leave(0)
        self.assertEqual(room.seat(), 0)
        room = load_solution(855, "ExamRoom")(10**9)
        self.assertEqual([room.seat() for _ in range(3)], [0, 999_999_999, 499_999_999])

    def test_856(self):
        solve = load_solution(856)().scoreOfParentheses
        self.assertEqual(solve("()"), 1)
        self.assertEqual(solve("(())"), 2)
        self.assertEqual(solve("(()(()))"), 6)
        self.assertEqual(solve("(" * 25 + ")" * 25), 2**24)

    def test_857(self):
        solve = load_solution(857)().mincostToHireWorkers
        self.assertAlmostEqual(solve([10, 20, 5], [70, 50, 30], 2), 105)
        self.assertAlmostEqual(solve([3, 1, 10, 10, 1], [4, 8, 2, 2, 7], 3), 92/3)
        self.assertAlmostEqual(solve([3], [17], 1), 17)

    def test_858(self):
        solve = load_solution(858)().mirrorReflection
        self.assertEqual(solve(2, 1), 2)
        self.assertEqual(solve(3, 1), 1)
        self.assertEqual(solve(3, 2), 0)
        self.assertEqual(solve(1000, 1000), 1)

    def test_859(self):
        solve = load_solution(859)().buddyStrings
        self.assertTrue(solve("ab", "ba"))
        self.assertFalse(solve("ab", "ab"))
        self.assertTrue(solve("aa", "aa"))
        self.assertFalse(solve("abcd", "badc"))
        self.assertFalse(solve("a", "aa"))

    def test_860(self):
        solve = load_solution(860)().lemonadeChange
        self.assertTrue(solve([5, 5, 5, 10, 20]))
        self.assertFalse(solve([5, 5, 10, 10, 20]))
        self.assertFalse(solve([10]))
        self.assertTrue(solve([5, 5, 5, 20]))


class Differential841To860Tests(unittest.TestCase):
    def test_843_guesses_for_random_words(self):
        rng = random.Random(843)
        solve = load_solution(843)().findSecretWord
        words = sorted({"".join(rng.choices("abcdefghijklmnopqrstuvwxyz", k=6)) for _ in range(100)})
        for secret in words:
            master = SimulatedMaster(words, secret)
            solve(words, master)
            self.assertTrue(master.solved, secret)

    def test_844_against_stack(self):
        solve = load_solution(844)().backspaceCompare
        rng = random.Random(844)

        def apply(text):
            stack = []
            for c in text:
                if c == "#":
                    if stack:
                        stack.pop()
                else:
                    stack.append(c)
            return stack

        for _ in range(250):
            s = "".join(rng.choices("abc#", k=rng.randint(1, 20)))
            t = "".join(rng.choices("abc#", k=rng.randint(1, 20)))
            self.assertEqual(solve(s, t), apply(s) == apply(t))

    def test_845_against_every_subarray(self):
        solve = load_solution(845)().longestMountain
        rng = random.Random(845)
        for _ in range(150):
            a = [rng.randrange(5) for _ in range(rng.randrange(1, 15))]
            expected = 0
            for i in range(len(a)):
                for j in range(i+2, len(a)):
                    for k in range(i+1, j):
                        if all(a[t] < a[t+1] for t in range(i, k)) and all(a[t] > a[t+1] for t in range(k, j)):
                            expected = max(expected, j-i+1)
            self.assertEqual(solve(a), expected, a)

    def test_850_against_unit_cells(self):
        solve = load_solution(850)().rectangleArea
        rng = random.Random(850)
        for _ in range(200):
            rectangles = []
            cells = set()
            for _ in range(rng.randint(1, 12)):
                x1, x2 = sorted(rng.sample(range(9), 2))
                y1, y2 = sorted(rng.sample(range(9), 2))
                rectangles.append([x1, y1, x2, y2])
                cells.update(product(range(x1, x2), range(y1, y2)))
            self.assertEqual(solve(rectangles), len(cells), rectangles)

    def test_854_against_unrestricted_swaps(self):
        solve = load_solution(854)().kSimilarity
        rng = random.Random(854)

        def brute(start, end):
            queue = deque([(start, 0)])
            seen = {start}
            while queue:
                word, steps = queue.popleft()
                if word == end:
                    return steps
                for i, j in combinations(range(len(word)), 2):
                    chars = list(word)
                    chars[i], chars[j] = chars[j], chars[i]
                    nxt = "".join(chars)
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, steps+1))

        for _ in range(100):
            s = "".join(rng.choices("abc", k=rng.randint(1, 7)))
            t = "".join(rng.sample(s, len(s)))
            self.assertEqual(solve(s, t), brute(s, t), (s, t))

    def test_855_against_direct_seat_selection(self):
        room_type = load_solution(855, "ExamRoom")
        rng = random.Random(855)
        for n in range(1, 25):
            room = room_type(n)
            occupied = set()
            for _ in range(400):
                if occupied and (len(occupied) == n or rng.random() < 0.4):
                    seat = rng.choice(sorted(occupied))
                    room.leave(seat)
                    occupied.remove(seat)
                else:
                    expected = max((p for p in range(n) if p not in occupied),
                                   key=lambda p: (min((abs(p-q) for q in occupied), default=n), -p))
                    self.assertEqual(room.seat(), expected, (n, occupied))
                    occupied.add(expected)

    def test_857_against_every_worker_group(self):
        solve = load_solution(857)().mincostToHireWorkers
        rng = random.Random(857)
        for _ in range(200):
            n = rng.randint(1, 9)
            quality = [rng.randint(1, 20) for _ in range(n)]
            wage = [rng.randint(1, 100) for _ in range(n)]
            k = rng.randint(1, n)
            expected = min(max(wage[i]/quality[i] for i in group) * sum(quality[i] for i in group)
                           for group in combinations(range(n), k))
            self.assertAlmostEqual(solve(quality, wage, k), expected, places=9)


if __name__ == "__main__":
    unittest.main()
