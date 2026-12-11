from itertools import combinations, permutations, product
import unittest

from tests.helpers import ListNode, load_solution


class Batch2481To2490Tests(unittest.TestCase):
    def test_2481(self):
        solve = load_solution(2481)().numberOfCuts
        self.assertEqual([solve(n) for n in range(1, 7)], [0, 1, 3, 2, 5, 3])

    def test_2482(self):
        solve = load_solution(2482)().onesMinusZeros
        self.assertEqual(solve([[0, 1, 1], [1, 0, 1], [0, 0, 1]]), [[0, 0, 4], [0, 0, 4], [-2, -2, 2]])
        self.assertEqual(solve([[0], [1]]), [[-1], [1]])

    def test_2483(self):
        solve = load_solution(2483)().bestClosingTime
        self.assertEqual(solve('YYNY'), 2)
        self.assertEqual(solve('NNNN'), 0)
        self.assertEqual(solve('YYYY'), 4)

    def test_2484(self):
        solve = load_solution(2484)().countPalindromes
        for chars in product('01', repeat=8):
            expected = sum(p == p[::-1] for p in combinations(chars, 5))
            self.assertEqual(solve(''.join(chars)), expected)
        self.assertEqual(solve('103301'), 2)
        self.assertEqual(solve('01234'), 0)

    def test_2485(self):
        solve = load_solution(2485)().pivotInteger
        self.assertEqual(solve(8), 6)
        self.assertEqual(solve(4), -1)
        self.assertEqual(solve(1), 1)

    def test_2486(self):
        solve = load_solution(2486)().appendCharacters
        self.assertEqual(solve('coaching', 'coding'), 4)
        self.assertEqual(solve('abcde', 'a'), 0)
        self.assertEqual(solve('z', 'abcde'), 5)

    def test_2487(self):
        solve = load_solution(2487)().removeNodes
        for values, expected in [([5, 2, 13, 3, 8], [13, 8]), ([2, 2, 1], [2, 2, 1]), ([7], [7])]:
            head = None
            for value in reversed(values):
                head = ListNode(value, head)
            result = solve(head)
            actual = []
            while result:
                actual.append(result.val)
                result = result.next
            self.assertEqual(actual, expected)

    def test_2488(self):
        solve = load_solution(2488)().countSubarrays
        for values in permutations(range(1, 6)):
            for k in values:
                expected = sum(
                    sorted(values[i:j])[(j - i - 1) // 2] == k
                    for i in range(5) for j in range(i + 1, 6)
                )
                self.assertEqual(solve(values, k), expected)

    def test_2490(self):
        solve = load_solution(2490)().isCircularSentence
        self.assertTrue(solve('leetcode exercises sound delightful'))
        self.assertTrue(solve('eetcode'))
        self.assertFalse(solve('Leetcode is cool'))
