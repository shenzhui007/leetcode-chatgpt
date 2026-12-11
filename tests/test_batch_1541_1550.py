import unittest
from tests.helpers import load_solution


class Batch1541To1550Tests(unittest.TestCase):
    def test_1541(self):
        solve = load_solution(1541)().minInsertions
        self.assertEqual([solve(s) for s in ('(()))', '())', '))())(', '(()(')], [1, 0, 3, 5])

    def test_1542(self):
        solve = load_solution(1542)().longestAwesome
        self.assertEqual([solve(s) for s in ('3242415', '12345678', '213123')], [5, 1, 6])

    def test_1544(self):
        solve = load_solution(1544)().makeGood
        self.assertEqual(solve('leEeetcode'), 'leetcode')
        self.assertEqual(solve('abBAcC'), '')

    def test_1545(self):
        solve = load_solution(1545)().findKthBit
        s = '0'
        for n in range(1, 6):
            self.assertEqual(''.join(solve(n, k) for k in range(1, len(s) + 1)), s)
            s += '1' + ''.join('1' if bit == '0' else '0' for bit in reversed(s))

    def test_1546(self):
        solve = load_solution(1546)().maxNonOverlapping
        self.assertEqual(solve([1, 1, 1, 1, 1], 2), 2)
        self.assertEqual(solve([-1, 3, 5, 1, 4, 2, -9], 6), 2)
        self.assertEqual(solve([0, 0, 0], 0), 3)

    def test_1547(self):
        solve = load_solution(1547)().minCost
        self.assertEqual(solve(7, [1, 3, 4, 5]), 16)
        self.assertEqual(solve(9, [5, 6, 1, 4, 2]), 22)

    def test_1550(self):
        solve = load_solution(1550)().threeConsecutiveOdds
        self.assertTrue(solve([2, 3, 5, 7, 8]))
        self.assertFalse(solve([1, 2, 3, 5, 2]))
