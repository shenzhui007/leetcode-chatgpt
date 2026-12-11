import unittest
from tests.helpers import load_solution


class Batch1551To1560Tests(unittest.TestCase):
    def test_1551(self):
        solve = load_solution(1551)().minOperations
        self.assertEqual([solve(n) for n in (1, 3, 6)], [0, 2, 9])

    def test_1552(self):
        solve = load_solution(1552)().maxDistance
        self.assertEqual(solve([1, 2, 3, 4, 7], 3), 3)
        self.assertEqual(solve([5, 4, 3, 2, 1, 10**9], 2), 10**9 - 1)

    def test_1553(self):
        solve = load_solution(1553)().minDays
        expected = [0]
        for n in range(1, 101):
            options = [expected[n - 1]] + [expected[n//d] for d in (2, 3) if n % d == 0]
            expected.append(1 + min(options))
        self.assertEqual([solve(n) for n in range(101)], expected)

    def test_1556(self):
        solve = load_solution(1556)().thousandSeparator
        self.assertEqual(solve(987654321), '987.654.321')
        self.assertEqual(solve(0), '0')

    def test_1557(self):
        self.assertEqual(load_solution(1557)().findSmallestSetOfVertices(
            6, [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]), [0, 3])

    def test_1558(self):
        solve = load_solution(1558)().minOperations
        self.assertEqual([solve(a) for a in ([1, 5], [2, 2], [0, 0])], [5, 3, 0])

    def test_1559(self):
        solve = load_solution(1559)().containsCycle
        self.assertTrue(solve([list('aaaa'), list('abba'), list('abba'), list('aaaa')]))
        self.assertFalse(solve([list('aab'), list('aba'), list('aaa')]))
        self.assertFalse(solve([list('aaaa')]))

    def test_1560(self):
        solve = load_solution(1560)().mostVisited
        self.assertEqual(solve(4, [1, 3, 1, 2]), [1, 2])
        self.assertEqual(solve(5, [4, 2]), [1, 2, 4, 5])
