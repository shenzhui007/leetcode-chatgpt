import unittest
from tests.helpers import load_solution


class Batch1621To1630Tests(unittest.TestCase):
    def test_1621(self):
        solve = load_solution(1621)().numberOfSets
        self.assertEqual([solve(n, k) for n, k in ((4, 2), (3, 1), (3, 2))], [5, 3, 1])

    def test_1622(self):
        fancy = load_solution(1622, 'Fancy')()
        fancy.append(2)
        fancy.addAll(3)
        fancy.append(7)
        fancy.multAll(2)
        self.assertEqual(fancy.getIndex(0), 10)
        fancy.addAll(3)
        fancy.append(10)
        fancy.multAll(2)
        self.assertEqual([fancy.getIndex(i) for i in range(4)], [26, 34, 20, -1])

    def test_1624(self):
        solve = load_solution(1624)().maxLengthBetweenEqualCharacters
        self.assertEqual([solve(s) for s in ('aa', 'abca', 'cbzxy')], [0, 2, -1])

    def test_1625(self):
        solve = load_solution(1625)().findLexSmallestString
        self.assertEqual(solve('5525', 9, 2), '2050')
        self.assertEqual(solve('74', 5, 1), '24')

    def test_1626(self):
        solve = load_solution(1626)().bestTeamScore
        self.assertEqual(solve([4, 5, 6, 5], [2, 1, 2, 1]), 16)
        self.assertEqual(solve([1, 2, 3, 5], [1, 2, 3, 4]), 11)

    def test_1627(self):
        solve = load_solution(1627)().areConnected
        self.assertEqual(solve(6, 2, [[1, 4], [2, 5], [3, 6]]), [False, False, True])
        self.assertEqual(solve(6, 0, [[1, 4], [2, 5]]), [True, True])

    def test_1629(self):
        self.assertEqual(load_solution(1629)().slowestKey([9, 29, 49, 50], 'cbcd'), 'c')

    def test_1630(self):
        solve = load_solution(1630)().checkArithmeticSubarrays
        self.assertEqual(solve([4, 6, 5, 9, 3, 7], [0, 0, 2], [2, 3, 5]), [True, False, True])
        self.assertEqual(solve([3, 3, 3], [0], [2]), [True])
