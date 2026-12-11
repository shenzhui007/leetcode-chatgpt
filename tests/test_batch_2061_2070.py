import unittest
from tests.helpers import load_solution


class Batch2061To2070Tests(unittest.TestCase):
    def test_2062(self):
        solve = load_solution(2062)().countVowelSubstrings
        self.assertEqual(solve('aeiouu'), 2)
        self.assertEqual(solve('cuaieuouac'), 7)
        self.assertEqual(solve('unicornarihan'), 0)

    def test_2063(self):
        solve = load_solution(2063)().countVowels
        self.assertEqual(solve('aba'), 6)
        self.assertEqual(solve('abc'), 3)
        self.assertEqual(solve('ltcd'), 0)

    def test_2064(self):
        solve = load_solution(2064)().minimizedMaximum
        self.assertEqual(solve(6, [11, 6]), 3)
        self.assertEqual(solve(7, [15, 10, 10]), 5)
        self.assertEqual(solve(1, [100000]), 100000)

    def test_2065(self):
        solve = load_solution(2065)().maximalPathQuality
        self.assertEqual(solve([0, 32, 10, 43], [[0,1,10],[1,2,15],[0,3,10]], 49), 75)
        self.assertEqual(solve([5, 20], [[0,1,10]], 15), 5)
        self.assertEqual(solve([9, 20], [], 25), 9)

    def test_2068(self):
        solve = load_solution(2068)().checkAlmostEquivalent
        self.assertFalse(solve('aaaa', 'bccb'))
        self.assertTrue(solve('abcdeef', 'abaaacc'))

    def test_2069(self):
        robot = load_solution(2069, 'Robot')(6, 3)
        self.assertEqual(robot.getDir(), 'East')
        for steps, position, direction in [
            (5, [5,0], 'East'), (2, [5,2], 'North'),
            (5, [0,2], 'West'), (2, [0,0], 'South'), (15, [1,0], 'East'),
        ]:
            robot.step(steps)
            self.assertEqual(robot.getPos(), position)
            self.assertEqual(robot.getDir(), direction)

    def test_2070(self):
        solve = load_solution(2070)().maximumBeauty
        self.assertEqual(solve([[1,2],[3,2],[2,4],[5,6],[3,5]], [1,2,3,4,5,6]), [2,4,5,5,6,6])
        self.assertEqual(solve([[10,1000]], [5]), [0])
