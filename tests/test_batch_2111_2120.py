from itertools import product
from math import prod
import unittest
from tests.helpers import load_solution


class Batch2111To2120Tests(unittest.TestCase):
    def test_2111(self):
        solve = load_solution(2111)().kIncreasing
        self.assertEqual(solve([5,4,3,2,1], 1), 4)
        self.assertEqual(solve([4,1,5,2,6,2], 2), 0)
        self.assertEqual(solve([4,1,5,2,6,2], 3), 2)

    def test_2114(self):
        solve = load_solution(2114)().mostWordsFound
        self.assertEqual(solve(['alice and bob love leetcode','i think so too','this is great thanks very much']), 6)
        self.assertEqual(solve(['hello']), 1)

    def test_2115(self):
        solve = load_solution(2115)().findAllRecipes
        self.assertEqual(solve(['bread','sandwich'], [['yeast','flour'],['bread','meat']], ['yeast','flour','meat']),
                         ['bread','sandwich'])
        self.assertEqual(solve(['a','b'], [['b'],['a']], ['c']), [])

    def test_2116(self):
        solve = load_solution(2116)().canBeValid
        for chars in product('()', repeat=4):
            for locks in product('01', repeat=4):
                candidates = ('(())','()()')
                expected = any(all(lock == '0' or chars[i] == candidate[i] for i, lock in enumerate(locks))
                               for candidate in candidates)
                self.assertEqual(solve(''.join(chars), ''.join(locks)), expected)
        self.assertFalse(solve(')', '0'))

    def test_2117(self):
        solve = load_solution(2117)().abbreviateProduct
        for left, right in [(1,4),(2,11),(371,375),(67,135),(9900,10000)]:
            decimal = str(prod(range(left,right+1)))
            trimmed = decimal.rstrip('0')
            expected = trimmed if len(trimmed) <= 10 else trimmed[:5] + '...' + trimmed[-5:]
            self.assertEqual(solve(left,right), expected + 'e' + str(len(decimal) - len(trimmed)))
        self.assertEqual(solve(1,10000), '28462...79008e2499')

    def test_2119(self):
        solve = load_solution(2119)().isSameAfterReversals
        self.assertTrue(solve(0))
        self.assertTrue(solve(526))
        self.assertFalse(solve(1800))

    def test_2120(self):
        solve = load_solution(2120)().executeInstructions
        self.assertEqual(solve(3,[0,1],'RRDDLU'), [1,5,4,3,1,0])
        self.assertEqual(solve(1,[0,0],'LRUD'), [0,0,0,0])
