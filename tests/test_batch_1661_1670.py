import unittest
from itertools import permutations
from random import Random
from tests.helpers import ListNode, load_solution


class Batch1661To1670Tests(unittest.TestCase):
    def test_1662(self):
        solve = load_solution(1662)().arrayStringsAreEqual
        self.assertTrue(solve(['ab', 'c'], ['a', 'bc']))
        self.assertFalse(solve(['a', 'cb'], ['ab', 'c']))

    def test_1663(self):
        solve = load_solution(1663)().getSmallestString
        self.assertEqual(solve(3, 27), 'aay')
        self.assertEqual(solve(2, 52), 'zz')

    def test_1664(self):
        solve = load_solution(1664)().waysToMakeFair
        self.assertEqual([solve(a) for a in ([2, 1, 6, 4], [1, 1, 1], [1, 2, 3])], [1, 3, 0])

    def test_1665(self):
        solve = load_solution(1665)().minimumEffort
        tasks = [[1, 2], [2, 4], [4, 8]]
        expected = min(max(sum(task[0] for task in order[:i]) + need
                           for i, (_, need) in enumerate(order)) for order in permutations(tasks))
        self.assertEqual(solve(tasks), expected)

    def test_1668(self):
        solve = load_solution(1668)().maxRepeating
        self.assertEqual([solve('ababc', w) for w in ('ab', 'ba', 'ac')], [2, 1, 0])

    def test_1669(self):
        def nodes(values):
            head = None
            for value in reversed(values):
                head = ListNode(value, head)
            return head

        result = load_solution(1669)().mergeInBetween(nodes([0, 1, 2, 3, 4]), 1, 3, nodes([8, 9]))
        values = []
        while result:
            values.append(result.val)
            result = result.next
        self.assertEqual(values, [0, 8, 9, 4])

    def test_1670(self):
        queue = load_solution(1670, 'FrontMiddleBackQueue')()
        random = Random(19)
        reference = []
        for value in range(100):
            action = random.randrange(6)
            if action < 3:
                getattr(queue, ('pushFront', 'pushMiddle', 'pushBack')[action])(value)
                reference.insert((0, len(reference)//2, len(reference))[action], value)
            else:
                result = getattr(queue, ('popFront', 'popMiddle', 'popBack')[action - 3])()
                index = (0, (len(reference) - 1)//2, -1)[action - 3]
                expected = reference.pop(index) if reference else -1
                self.assertEqual(result, expected)
