import unittest
from itertools import product
from tests.helpers import load_solution


class Batch1571To1580Tests(unittest.TestCase):
    def test_1572(self):
        self.assertEqual(load_solution(1572)().diagonalSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 25)

    def test_1573(self):
        solve = load_solution(1573)().numWays
        self.assertEqual([solve(s) for s in ('10101', '1001', '0000')], [4, 0, 3])

    def test_1574(self):
        solve = load_solution(1574)().findLengthOfShortestSubarray
        for values in product(range(3), repeat=5):
            expected = min(j - i for i in range(6) for j in range(i, 6)
                           if list(values[:i] + values[j:]) == sorted(values[:i] + values[j:]))
            self.assertEqual(solve(list(values)), expected)

    def test_1575(self):
        solve = load_solution(1575)().countRoutes
        self.assertEqual(solve([2, 3, 6, 8, 4], 1, 3, 5), 4)
        self.assertEqual(solve([1, 2], 0, 0, 2), 2)

    def test_1576(self):
        solve = load_solution(1576)().modifyString
        answer = solve('?zs??')
        self.assertEqual(answer[1:3], 'zs')
        self.assertNotIn('?', answer)
        self.assertTrue(all(a != b for a, b in zip(answer, answer[1:])))

    def test_1577(self):
        solve = load_solution(1577)().numTriplets
        self.assertEqual(solve([7, 4], [5, 2, 8, 9]), 1)
        self.assertEqual(solve([1, 1], [1, 1, 1]), 9)

    def test_1578(self):
        solve = load_solution(1578)().minCost
        self.assertEqual(solve('abaac', [1, 2, 3, 4, 5]), 3)
        self.assertEqual(solve('aaaa', [4, 1, 3, 2]), 6)

    def test_1579(self):
        solve = load_solution(1579)().maxNumEdgesToRemove
        self.assertEqual(solve(4, [[3, 1, 2], [3, 2, 3], [1, 1, 3], [1, 2, 4], [1, 1, 2], [2, 3, 4]]), 2)
        self.assertEqual(solve(4, [[3, 2, 3], [1, 1, 2], [2, 3, 4]]), -1)
