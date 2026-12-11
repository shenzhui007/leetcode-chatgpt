import unittest

from tests.helpers import load_solution


class Batch1461To1470Tests(unittest.TestCase):
    def test_1461(self):
        solve = load_solution(1461)().hasAllCodes
        self.assertTrue(solve('00110110', 2))
        self.assertFalse(solve('0110', 2))

    def test_1462(self):
        solve = load_solution(1462)().checkIfPrerequisite
        self.assertEqual(solve(4, [[3, 2], [2, 0], [0, 1]], [[3, 1], [1, 0], [2, 1]]),
                         [True, False, True])

    def test_1463(self):
        solve = load_solution(1463)().cherryPickup
        self.assertEqual(solve([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]), 24)
        self.assertEqual(solve([[0, 0, 0], [0, 9, 0]]), 9)

    def test_1464(self):
        solve = load_solution(1464)().maxProduct
        self.assertEqual(solve([3, 4, 5, 2]), 12)
        self.assertEqual(solve([9, 9]), 64)

    def test_1465(self):
        self.assertEqual(load_solution(1465)().maxArea(5, 4, [1, 2, 4], [1, 3]), 4)

    def test_1466(self):
        solve = load_solution(1466)().minReorder
        self.assertEqual(solve(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]), 3)
        self.assertEqual(solve(3, [[2, 1], [1, 0]]), 0)

    def test_1467(self):
        solve = load_solution(1467)().getProbability
        self.assertAlmostEqual(solve([1, 1]), 1)
        self.assertAlmostEqual(solve([2, 1, 1]), 2 / 3)
        self.assertAlmostEqual(solve([1, 2, 1, 2]), 3 / 5)

    def test_1470(self):
        self.assertEqual(load_solution(1470)().shuffle([2, 5, 1, 3, 4, 7], 3),
                         [2, 3, 5, 4, 1, 7])
