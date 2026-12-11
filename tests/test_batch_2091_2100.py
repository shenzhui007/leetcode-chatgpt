from collections import Counter
import unittest
from tests.helpers import load_solution


class Batch2091To2100Tests(unittest.TestCase):
    def test_2091(self):
        solve = load_solution(2091)().minimumDeletions
        self.assertEqual(solve([2,10,7,5,4,1,8,6]), 5)
        self.assertEqual(solve([0,-4,19,1,8,-2,-3,5]), 3)
        self.assertEqual(solve([101]), 1)

    def test_2092(self):
        solve = load_solution(2092)().findAllPeople
        self.assertEqual(set(solve(6, [[1,2,5],[2,3,8],[1,5,10]], 1)), {0,1,2,3,5})
        self.assertEqual(set(solve(5, [[3,4,1],[2,3,2],[1,2,2]], 1)), {0,1,2,3})

    def test_2094(self):
        solve = load_solution(2094)().findEvenNumbers
        self.assertEqual(solve([2,1,3,0]), [102,120,130,132,210,230,302,310,312,320])
        self.assertEqual(solve([2,2,8,8,2]), [222,228,282,288,822,828,882])
        self.assertEqual(solve([3,7,5]), [])

    def test_2095(self):
        solve = load_solution(2095)().deleteMiddle
        class Node:
            def __init__(self, value, following):
                self.val, self.next = value, following

        def run(values):
            head = None
            for value in reversed(values):
                head = Node(value, head)
            node = solve(head)
            result = []
            while node:
                result.append(node.val)
                node = node.next
            return result

        for length in range(1, 9):
            values = list(range(length))
            self.assertEqual(run(values), values[:length//2] + values[length//2+1:])

    def test_2096(self):
        solve = load_solution(2096)().getDirections
        class Node:
            def __init__(self, val, left=None, right=None):
                self.val, self.left, self.right = val, left, right

        root = Node(5, Node(1, Node(3)), Node(2, Node(6), Node(4)))
        self.assertEqual(solve(root, 3, 6), 'UURL')
        self.assertEqual(solve(root, 2, 6), 'L')
        self.assertEqual(solve(root, 4, 5), 'UU')

    def test_2097(self):
        solve = load_solution(2097)().validArrangement
        for pairs in ([[5,1],[4,5],[11,9],[9,4]], [[1,3],[3,2],[2,1]], [[1,2],[1,3],[2,1]]):
            result = solve(pairs)
            self.assertEqual(Counter(map(tuple, result)), Counter(map(tuple, pairs)))
            self.assertTrue(all(a[1] == b[0] for a, b in zip(result, result[1:])))

    def test_2099(self):
        solve = load_solution(2099)().maxSubsequence
        self.assertEqual(solve([2,1,3,3], 2), [3,3])
        self.assertEqual(solve([-1,-2,3,4], 3), [-1,3,4])

    def test_2100(self):
        solve = load_solution(2100)().goodDaysToRobBank
        self.assertEqual(solve([5,3,3,3,5,6,2], 2), [2,3])
        self.assertEqual(solve([1,1,1,1,1], 0), [0,1,2,3,4])
        self.assertEqual(solve([1,2,3,4,5,6], 2), [])
