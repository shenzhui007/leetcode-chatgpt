from itertools import product
import unittest

from tests.helpers import load_solution, TreeNode


class Batch2451To2460Tests(unittest.TestCase):
    def test_2451(self):
        solve = load_solution(2451)().oddString
        self.assertEqual(solve(['adc', 'wzy', 'abc']), 'abc')
        self.assertEqual(solve(['aaa', 'bob', 'ccc', 'ddd']), 'bob')

    def test_2452(self):
        solve = load_solution(2452)().twoEditWords
        self.assertEqual(solve(['word', 'note', 'ants', 'wood'], ['wood', 'joke', 'moat']), ['word', 'note', 'wood'])
        self.assertEqual(solve(['aa', 'aa'], ['zz']), ['aa', 'aa'])

    def test_2453(self):
        solve = load_solution(2453)().destroyTargets
        self.assertEqual(solve([3, 7, 8, 1, 1, 5], 2), 1)
        self.assertEqual(solve([6, 2, 5, 3], 3), 2)

    def test_2454(self):
        solve = load_solution(2454)().secondGreaterElement
        for values in product(range(4), repeat=5):
            expected = []
            for i, value in enumerate(values):
                larger = [other for other in values[i + 1:] if other > value]
                expected.append(larger[1] if len(larger) >= 2 else -1)
            self.assertEqual(solve(values), expected)

    def test_2455(self):
        solve = load_solution(2455)().averageValue
        self.assertEqual(solve([1, 3, 6, 10, 12, 15]), 9)
        self.assertEqual(solve([1, 9, 4]), 0)

    def test_2456(self):
        solve = load_solution(2456)().mostPopularCreator
        self.assertEqual(sorted(solve(['a', 'b', 'a', 'b'], ['z', 'c', 'a', 'j'], [2, 4, 2, 0])), [['a', 'a'], ['b', 'c']])
        self.assertEqual(solve(['a'], ['z'], [0]), [['a', 'z']])

    def test_2457(self):
        solve = load_solution(2457)().makeIntegerBeautiful
        self.assertEqual(solve(467, 6), 33)
        self.assertEqual(solve(1, 1), 0)
        self.assertEqual(solve(999999999999, 1), 1)
        for n in range(1, 100):
            for target in (1, 7, 11):
                expected = next(x for x in range(1000) if sum(map(int, str(n + x))) <= target)
                self.assertEqual(solve(n, target), expected)

    def test_2458(self):
        solve = load_solution(2458)().treeQueries
        root = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3, TreeNode(5, TreeNode(6))))
        self.assertEqual(solve(root, [2, 3, 4, 5, 6]), [3, 2, 3, 2, 2])
        chain = TreeNode(2000)
        for value in range(1999, 0, -1):
            chain = TreeNode(value, chain)
        self.assertEqual(solve(chain, [2, 1000, 2000]), [0, 998, 1998])

    def test_2460(self):
        solve = load_solution(2460)().applyOperations
        self.assertEqual(solve([1, 2, 2, 1, 1, 0]), [1, 4, 2, 0, 0, 0])
        self.assertEqual(solve([2, 2, 2]), [4, 2, 0])
        self.assertEqual(solve([0, 0, 0]), [0, 0, 0])
