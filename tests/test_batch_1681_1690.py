import unittest
from itertools import product
from tests.helpers import load_solution


class Batch1681To1690Tests(unittest.TestCase):
    def test_1681(self):
        solve = load_solution(1681)().minimumIncompatibility
        self.assertEqual(solve([1, 2, 1, 4], 2), 4)
        self.assertEqual(solve([6, 3, 8, 1, 3, 1, 2, 2], 4), 6)
        self.assertEqual(solve([5, 3, 3, 6, 3, 3], 3), -1)

    def test_1684(self):
        self.assertEqual(load_solution(1684)().countConsistentStrings(
            'ab', ['ad', 'bd', 'aaab', 'baa', 'badab']), 2)

    def test_1685(self):
        self.assertEqual(load_solution(1685)().getSumAbsoluteDifferences([2, 3, 5]), [4, 3, 5])

    def test_1686(self):
        solve = load_solution(1686)().stoneGameVI
        self.assertEqual(solve([1, 3], [2, 1]), 1)
        self.assertEqual(solve([1, 2], [3, 1]), 0)

    def test_1687(self):
        solve = load_solution(1687)().boxDelivering
        for ports in product((1, 2), repeat=5):
            boxes = [[port, i % 3 + 1] for i, port in enumerate(ports)]
            for capacity in (2, 3, 5):
                expected = [0] + [100] * len(boxes)
                for end in range(1, len(boxes) + 1):
                    for start in range(max(0, end - capacity), end):
                        if sum(w for _, w in boxes[start:end]) <= 5:
                            cost = 2 + sum(ports[i] != ports[i - 1] for i in range(start + 1, end))
                            expected[end] = min(expected[end], expected[start] + cost)
                self.assertEqual(solve(boxes, 2, capacity, 5), expected[-1])

    def test_1688(self):
        self.assertEqual(load_solution(1688)().numberOfMatches(14), 13)

    def test_1689(self):
        self.assertEqual(load_solution(1689)().minPartitions('82734'), 8)

    def test_1690(self):
        solve = load_solution(1690)().stoneGameVII
        self.assertEqual(solve([5, 3, 1, 4, 2]), 6)
        self.assertEqual(solve([7, 90, 5, 1, 100, 10, 10, 2]), 122)
