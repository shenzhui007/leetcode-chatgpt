from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2081To2090Tests(unittest.TestCase):
    def test_2081(self):
        solve = load_solution(2081)().kMirror
        self.assertEqual(solve(2, 5), 25)
        self.assertEqual(solve(3, 7), 499)
        self.assertEqual(solve(7, 17), 20379000)

    def test_2085(self):
        solve = load_solution(2085)().countWords
        self.assertEqual(solve(['leetcode','is','amazing','as','is'], ['amazing','leetcode','is']), 2)
        self.assertEqual(solve(['a','ab'], ['a','a','a','ab']), 1)

    def test_2086(self):
        solve = load_solution(2086)().minimumBuckets
        self.assertEqual(solve('H..H'), 2)
        self.assertEqual(solve('.H.H.'), 1)
        self.assertEqual(solve('.HHH.'), -1)
        self.assertEqual(solve('...'), 0)

    def test_2087(self):
        solve = load_solution(2087)().minCost
        self.assertEqual(solve([1,0], [2,3], [5,4,3], [8,2,6,7]), 18)
        self.assertEqual(solve([2,3], [1,0], [5,4,3], [8,2,6,7]), 20)
        self.assertEqual(solve([0,0], [0,0], [5], [26]), 0)

    def test_2088(self):
        solve = load_solution(2088)().countPyramids
        for bits in product((0, 1), repeat=9):
            grid = [list(bits[i:i+3]) for i in range(0, 9, 3)]
            expected = 0
            for apex_row in range(3):
                for direction in (-1, 1):
                    for height in (2, 3):
                        if not 0 <= apex_row + direction * (height-1) < 3 or height > 2:
                            continue
                        expected += all(grid[apex_row+direction*depth][col]
                                        for depth in range(height)
                                        for col in range(1-depth, 2+depth))
            self.assertEqual(solve(grid), expected)
        self.assertEqual(solve([[1]*5 for _ in range(3)]), 14)

    def test_2089(self):
        solve = load_solution(2089)().targetIndices
        self.assertEqual(solve([1,2,5,2,3], 2), [1,2])
        self.assertEqual(solve([1,2,5,2,3], 4), [])

    def test_2090(self):
        solve = load_solution(2090)().getAverages
        self.assertEqual(solve([7,4,3,9,1,8,5,2,6], 3), [-1,-1,-1,5,4,4,-1,-1,-1])
        self.assertEqual(solve([100000], 0), [100000])
        self.assertEqual(solve([1,2,3], 2), [-1,-1,-1])
