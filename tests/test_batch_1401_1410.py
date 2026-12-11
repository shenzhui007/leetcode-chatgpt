from functools import cache
from itertools import product
import unittest

from tests.helpers import load_solution


class Batch1401To1410Tests(unittest.TestCase):
    def test_1401(self):
        solve = load_solution(1401)().checkOverlap
        self.assertTrue(solve(1, 0, 0, 1, -1, 3, 1))
        self.assertFalse(solve(1, 0, 0, 1, 1, 3, 3))
        self.assertTrue(solve(1, 2, 2, 0, 0, 4, 4))

    def test_1402(self):
        solve = load_solution(1402)().maxSatisfaction
        self.assertEqual(solve([-1, -8, 0, 5, -9]), 14)
        self.assertEqual(solve([-1, -2]), 0)

    def test_1403(self):
        solve = load_solution(1403)().minSubsequence
        self.assertEqual(solve([4, 3, 10, 9, 8]), [10, 9])
        self.assertEqual(solve([1, 1]), [1, 1])

    def test_1404(self):
        solve = load_solution(1404)().numSteps
        for number in range(1, 128):
            value = number
            steps = 0
            while value > 1:
                value = value + 1 if value % 2 else value // 2
                steps += 1
            self.assertEqual(solve(bin(number)[2:]), steps)

    def test_1405(self):
        solve = load_solution(1405)().longestDiverseString

        @cache
        def longest(counts, tail):
            best = 0
            for i, letter in enumerate('abc'):
                if counts[i] and tail != letter * 2:
                    remaining = list(counts)
                    remaining[i] -= 1
                    best = max(best, 1 + longest(tuple(remaining), (tail + letter)[-2:]))
            return best

        for counts in product(range(4), repeat=3):
            answer = solve(*counts)
            self.assertEqual(len(answer), longest(counts, ''))
            for letter, count in zip('abc', counts):
                self.assertLessEqual(answer.count(letter), count)
                self.assertNotIn(letter * 3, answer)

    def test_1406(self):
        solve = load_solution(1406)().stoneGameIII
        self.assertEqual(solve([1, 2, 3, 7]), 'Bob')
        self.assertEqual(solve([1, 2, 3, -9]), 'Alice')
        self.assertEqual(solve([1, 2, 3, 6]), 'Tie')

    def test_1408(self):
        solve = load_solution(1408)().stringMatching
        self.assertCountEqual(solve(['mass', 'as', 'hero', 'superhero']), ['as', 'hero'])
        self.assertEqual(solve(['one', 'two']), [])

    def test_1409(self):
        solve = load_solution(1409)().processQueries
        self.assertEqual(solve([3, 1, 2, 1], 5), [2, 1, 2, 1])
        self.assertEqual(solve([1, 1, 1], 3), [0, 0, 0])

    def test_1410(self):
        solve = load_solution(1410)().entityParser
        self.assertEqual(solve('&amp;gt; &quot;&lt;&frasl;&apos;'), '&gt; "</\'')
        self.assertEqual(solve('&bogus; &&amp; &'), '&bogus; && &')
