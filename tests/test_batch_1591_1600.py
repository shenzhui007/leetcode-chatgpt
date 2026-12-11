import unittest
from tests.helpers import load_solution


class Batch1591To1600Tests(unittest.TestCase):
    def test_1591(self):
        solve = load_solution(1591)().isPrintable
        self.assertTrue(solve([[1, 1, 1], [1, 2, 1], [1, 1, 1]]))
        self.assertFalse(solve([[1, 2, 1], [2, 1, 2], [1, 2, 1]]))

    def test_1592(self):
        solve = load_solution(1592)().reorderSpaces
        self.assertEqual(solve('  this   is  a sentence '), 'this   is   a   sentence')
        self.assertEqual(solve(' word '), 'word  ')

    def test_1593(self):
        solve = load_solution(1593)().maxUniqueSplit
        self.assertEqual([solve(s) for s in ('ababccc', 'aba', 'aa')], [5, 2, 1])

    def test_1594(self):
        solve = load_solution(1594)().maxProductPath
        self.assertEqual(solve([[1, -2, 1], [1, -2, 1], [3, -4, 1]]), 8)
        self.assertEqual(solve([[-1, -2, -3], [-2, -3, -3], [-3, -3, -2]]), -1)

    def test_1595(self):
        solve = load_solution(1595)().connectTwoGroups
        self.assertEqual(solve([[15, 96], [36, 2]]), 17)
        self.assertEqual(solve([[1, 3, 5], [4, 1, 1], [1, 5, 3]]), 4)

    def test_1598(self):
        self.assertEqual(load_solution(1598)().minOperations(['../', 'd1/', './', 'd2/', '../']), 1)

    def test_1599(self):
        solve = load_solution(1599)().minOperationsMaxProfit
        self.assertEqual(solve([8, 3], 5, 6), 3)
        self.assertEqual(solve([3, 4, 0, 5, 1], 1, 92), -1)

    def test_1600(self):
        tree = load_solution(1600, 'ThroneInheritance')('king')
        tree.birth('king', 'a')
        tree.birth('king', 'b')
        tree.birth('a', 'c')
        tree.death('a')
        self.assertEqual(tree.getInheritanceOrder(), ['king', 'c', 'b'])
