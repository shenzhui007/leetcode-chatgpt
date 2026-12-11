from itertools import product
import unittest

from tests.helpers import load_solution


class Batch2531To2540Tests(unittest.TestCase):
    def test_2531(self):
        solve = load_solution(2531)().isItPossible
        inputs = [''.join(chars) for length in range(1, 4) for chars in product('abc', repeat=length)]
        for a, b in product(inputs, repeat=2):
            expected = any(
                len(set(a[:i] + y + a[i + 1:])) == len(set(b[:j] + x + b[j + 1:]))
                for i, x in enumerate(a) for j, y in enumerate(b)
            )
            self.assertEqual(solve(a, b), expected)

    def test_2532(self):
        solve = load_solution(2532)().findCrossingTime
        self.assertEqual(solve(1, 3, [[1, 1, 2, 1], [1, 1, 3, 1], [1, 1, 4, 1]]), 6)
        self.assertEqual(solve(3, 2, [[1, 9, 1, 8], [10, 10, 10, 10]]), 50)
        self.assertEqual(solve(2, 1, [[1, 2, 3, 4]]), 16)
