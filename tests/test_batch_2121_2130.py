import itertools
import unittest
from tests.helpers import load_solution


class Batch2121To2130Tests(unittest.TestCase):
    def test_2121(self):
        solve = load_solution(2121)().getDistances
        self.assertEqual(solve([2,1,3,1,2,3,3]), [4,2,7,2,4,4,5])
        self.assertEqual(solve([10,5,10,10]), [5,0,3,4])

    def test_2122(self):
        solve = load_solution(2122)().recoverArray
        for values in itertools.combinations_with_replacement(range(3,7), 4):
            for offset in (1,2):
                observed = sorted([x-offset for x in values] + [x+offset for x in values])
                result = sorted(solve(observed[::-1]))
                gap = result[0] - observed[0]
                self.assertGreater(gap, 0)
                self.assertEqual(sorted([x-gap for x in result] + [x+gap for x in result]), observed)

    def test_2124(self):
        solve = load_solution(2124)().checkString
        self.assertTrue(solve('aaabbb'))
        self.assertFalse(solve('abab'))
        self.assertTrue(solve('bbb'))

    def test_2125(self):
        solve = load_solution(2125)().numberOfBeams
        self.assertEqual(solve(['011001','000000','010100','001000']), 8)
        self.assertEqual(solve(['000','111','000']), 0)

    def test_2126(self):
        solve = load_solution(2126)().asteroidsDestroyed
        self.assertTrue(solve(10,[3,9,19,5,21]))
        self.assertFalse(solve(5,[4,9,23,4]))

    def test_2127(self):
        solve = load_solution(2127)().maximumInvitations
        self.assertEqual(solve([2,2,1,2]), 3)
        self.assertEqual(solve([1,2,0]), 3)
        self.assertEqual(solve([1,0,3,2,0,3]), 6)

    def test_2129(self):
        solve = load_solution(2129)().capitalizeTitle
        self.assertEqual(solve('capiTalIze tHe titLe'), 'Capitalize The Title')
        self.assertEqual(solve('First leTTeR of EACH Word'), 'First Letter of Each Word')

    def test_2130(self):
        solve = load_solution(2130)().pairSum
        class Node:
            def __init__(self, value, following):
                self.val, self.next = value, following

        for values, expected in [([5,4,2,1],6), ([4,2,2,3],7), ([1,100000],100001)]:
            head = None
            for value in reversed(values):
                head = Node(value, head)
            self.assertEqual(solve(head), expected)
