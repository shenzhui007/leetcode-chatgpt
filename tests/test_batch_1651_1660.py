import unittest
from tests.helpers import load_solution


class Batch1651To1660Tests(unittest.TestCase):
    def test_1652(self):
        solve = load_solution(1652)().decrypt
        self.assertEqual(solve([5, 7, 1, 4], 3), [12, 10, 16, 13])
        self.assertEqual(solve([2, 4, 9, 3], -2), [12, 5, 6, 13])

    def test_1653(self):
        solve = load_solution(1653)().minimumDeletions
        self.assertEqual(solve('aababbab'), 2)
        self.assertEqual(solve('bbbb'), 0)

    def test_1654(self):
        solve = load_solution(1654)().minimumJumps
        self.assertEqual(solve([14, 4, 18, 1, 15], 3, 15, 9), 3)
        self.assertEqual(solve([8, 3, 16, 6, 12, 20], 15, 13, 11), -1)
        self.assertEqual(solve([1, 6, 2, 14, 5, 17, 4], 16, 9, 7), 2)

    def test_1655(self):
        solve = load_solution(1655)().canDistribute
        self.assertTrue(solve([1, 1, 2, 2], [2, 2]))
        self.assertTrue(solve([1, 1, 1, 1], [2, 2]))
        self.assertFalse(solve([1, 2, 3, 4], [2]))

    def test_1656(self):
        stream = load_solution(1656, 'OrderedStream')(3)
        self.assertEqual(stream.insert(2, 'bbbbb'), [])
        self.assertEqual(stream.insert(1, 'aaaaa'), ['aaaaa', 'bbbbb'])
        self.assertEqual(stream.insert(3, 'ccccc'), ['ccccc'])

    def test_1657(self):
        solve = load_solution(1657)().closeStrings
        self.assertTrue(solve('cabbba', 'abbccc'))
        self.assertFalse(solve('a', 'aa'))

    def test_1658(self):
        solve = load_solution(1658)().minOperations
        self.assertEqual(solve([1, 1, 4, 2, 3], 5), 2)
        self.assertEqual(solve([5, 6, 7, 8, 9], 4), -1)
        self.assertEqual(solve([1, 2], 3), 2)

    def test_1659(self):
        solve = load_solution(1659)().getMaxGridHappiness
        self.assertEqual(solve(2, 3, 1, 2), 240)
        self.assertEqual(solve(3, 1, 2, 1), 260)
        self.assertEqual(solve(2, 2, 4, 0), 240)
