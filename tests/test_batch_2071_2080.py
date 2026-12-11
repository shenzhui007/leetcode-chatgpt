from itertools import permutations, product
import unittest
from tests.helpers import load_solution


class Batch2071To2080Tests(unittest.TestCase):
    def test_2071(self):
        solve = load_solution(2071)().maxTaskAssign
        self.assertEqual(solve([3,2,1], [0,3,3], 1, 1), 3)
        self.assertEqual(solve([5,4], [0,0,0], 1, 5), 1)
        for tasks in product(range(1, 4), repeat=3):
            for workers in product(range(3), repeat=3):
                expected = 0
                for ordering in permutations(workers):
                    used = done = 0
                    for task, worker in zip(sorted(tasks), ordering):
                        if worker < task:
                            if task - worker > 1 or used:
                                break
                            used += 1
                        done += 1
                    expected = max(expected, done)
                self.assertEqual(solve(list(tasks), list(workers), 1, 1), expected)

    def test_2073(self):
        solve = load_solution(2073)().timeRequiredToBuy
        self.assertEqual(solve([2,3,2], 2), 6)
        self.assertEqual(solve([5,1,1,1], 0), 8)
        self.assertEqual(solve([1,100], 0), 1)

    def test_2074(self):
        solve = load_solution(2074)().reverseEvenLengthGroups
        class Node:
            def __init__(self, value, following):
                self.val, self.next = value, following

        def run(values):
            head = None
            for value in reversed(values):
                head = Node(value, head)
            result = []
            node = solve(head)
            while node:
                result.append(node.val)
                node = node.next
            return result

        self.assertEqual(run([5,2,6,3,9,1,7,3,8,4]), [5,6,2,3,9,1,4,8,3,7])
        self.assertEqual(run([1,1,0,6,5]), [1,0,1,5,6])
        self.assertEqual(run([1,2]), [1,2])

    def test_2075(self):
        solve = load_solution(2075)().decodeCiphertext
        self.assertEqual(solve('ch   ie   pr', 3), 'cipher')
        self.assertEqual(solve('coding', 1), 'coding')
        self.assertEqual(solve('', 2), '')

    def test_2076(self):
        solve = load_solution(2076)().friendRequests
        self.assertEqual(solve(3, [[0,1]], [[0,2],[2,1]]), [True,False])
        self.assertEqual(solve(5, [[0,1],[1,2],[2,3]], [[0,4],[1,2],[3,1],[3,4]]),
                         [True,False,True,False])
        self.assertEqual(solve(2, [], [[0,1],[1,0]]), [True,True])

    def test_2078(self):
        solve = load_solution(2078)().maxDistance
        self.assertEqual(solve([1,1,1,6,1,1,1]), 3)
        self.assertEqual(solve([1,8,3,8,3]), 4)

    def test_2079(self):
        solve = load_solution(2079)().wateringPlants
        self.assertEqual(solve([2,2,3,3], 5), 14)
        self.assertEqual(solve([1,1,1,4,2,3], 4), 30)

    def test_2080(self):
        query = load_solution(2080, 'RangeFreqQuery')([12,33,4,56,22,2,34,33,22,12,34,56]).query
        self.assertEqual(query(1, 2, 4), 1)
        self.assertEqual(query(0, 11, 33), 2)
        self.assertEqual(query(0, 11, 99), 0)
