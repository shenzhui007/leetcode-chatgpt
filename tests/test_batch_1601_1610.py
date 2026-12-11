import unittest
from tests.helpers import TreeNode, load_solution


class Batch1601To1610Tests(unittest.TestCase):
    def test_1601(self):
        solve = load_solution(1601)().maximumRequests
        self.assertEqual(solve(3, [[0, 0], [1, 2], [2, 1], [0, 1]]), 3)

    def test_1603(self):
        parking = load_solution(1603, 'ParkingSystem')(1, 1, 0)
        self.assertEqual([parking.addCar(t) for t in (1, 2, 3, 1)], [True, True, False, False])

    def test_1604(self):
        solve = load_solution(1604)().alertNames
        self.assertEqual(solve(['a'] * 3 + ['b'] * 3,
                               ['10:40', '10:00', '11:00', '10:00', '11:00', '11:01']), ['a'])

    def test_1605(self):
        rows, cols = [3, 8], [4, 7]
        matrix = load_solution(1605)().restoreMatrix(rows, cols)
        self.assertEqual(list(map(sum, matrix)), rows)
        self.assertEqual(list(map(sum, zip(*matrix))), cols)

    def test_1606(self):
        solve = load_solution(1606)().busiestServers
        self.assertEqual(solve(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]), [1])
        self.assertEqual(solve(3, [1, 2, 3, 4], [1, 2, 1, 2]), [0])

    def test_1608(self):
        solve = load_solution(1608)().specialArray
        self.assertEqual([solve(a) for a in ([3, 5], [0, 0], [0, 4, 3, 0, 4])], [2, -1, 3])

    def test_1609(self):
        solve = load_solution(1609)().isEvenOddTree
        self.assertTrue(solve(TreeNode(1, TreeNode(10), TreeNode(4))))
        self.assertFalse(solve(TreeNode(1, TreeNode(4), TreeNode(10))))

    def test_1610(self):
        solve = load_solution(1610)().visiblePoints
        self.assertEqual(solve([[2, 1], [2, 2], [3, 3]], 90, [1, 1]), 3)
        self.assertEqual(solve([[-1, -1], [-1, 1], [0, 0]], 90, [0, 0]), 3)
        self.assertEqual(solve([[0, 0]], 0, [0, 0]), 1)
