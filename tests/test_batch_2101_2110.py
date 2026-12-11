import itertools
import unittest
from tests.helpers import load_solution


class Batch2101To2110Tests(unittest.TestCase):
    def test_2101(self):
        solve = load_solution(2101)().maximumDetonation
        self.assertEqual(solve([[2,1,3],[6,1,4]]), 2)
        self.assertEqual(solve([[1,1,5],[10,10,5]]), 1)
        self.assertEqual(solve([[0,0,2],[2,0,2],[4,0,1]]), 3)

    def test_2102(self):
        tracker = load_solution(2102, 'SORTracker')()
        tracker.add('bradford', 2)
        tracker.add('branford', 3)
        self.assertEqual(tracker.get(), 'branford')
        tracker.add('alps', 2)
        self.assertEqual(tracker.get(), 'alps')
        tracker.add('orland', 2)
        self.assertEqual(tracker.get(), 'bradford')
        tracker.add('orlando', 3)
        self.assertEqual(tracker.get(), 'bradford')
        tracker.add('alpine', 2)
        self.assertEqual(tracker.get(), 'bradford')
        self.assertEqual(tracker.get(), 'orland')

    def test_2103(self):
        solve = load_solution(2103)().countPoints
        self.assertEqual(solve('B0B6G0R6R0R6G9'), 1)
        self.assertEqual(solve('G4'), 0)

    def test_2104(self):
        solve = load_solution(2104)().subArrayRanges
        for nums in itertools.product(range(-1, 2), repeat=5):
            expected = sum(max(nums[i:j]) - min(nums[i:j]) for i in range(5) for j in range(i+1, 6))
            self.assertEqual(solve(nums), expected)

    def test_2105(self):
        solve = load_solution(2105)().minimumRefill
        self.assertEqual(solve([2,2,3,3], 5, 5), 1)
        self.assertEqual(solve([2,2,3,3], 3, 4), 2)
        self.assertEqual(solve([2,4,5,1,2], 5, 7), 2)

    def test_2106(self):
        solve = load_solution(2106)().maxTotalFruits
        self.assertEqual(solve([[2,8],[6,3],[8,6]], 5, 4), 9)
        self.assertEqual(solve([[0,9],[4,1],[5,7],[6,2],[7,4],[10,9]], 5, 4), 14)
        self.assertEqual(solve([[0,3],[6,4],[8,5]], 3, 2), 0)

    def test_2108(self):
        solve = load_solution(2108)().firstPalindrome
        self.assertEqual(solve(['abc','car','ada','racecar','cool']), 'ada')
        self.assertEqual(solve(['def','ghi']), '')

    def test_2109(self):
        solve = load_solution(2109)().addSpaces
        self.assertEqual(solve('LeetcodeHelpsMeLearn', [8,13,15]), 'Leetcode Helps Me Learn')
        self.assertEqual(solve('abc', [0,2]), ' ab c')

    def test_2110(self):
        solve = load_solution(2110)().getDescentPeriods
        self.assertEqual(solve([3,2,1,4]), 7)
        self.assertEqual(solve([8,6,7,7]), 4)
