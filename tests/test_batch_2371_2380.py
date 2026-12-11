from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2371To2380Tests(unittest.TestCase):
    def test_2373(self):
        solve = load_solution(2373)().largestLocal
        self.assertEqual(solve([[9,9,8,1],[5,6,2,6],[8,2,6,4],[6,2,2,2]]), [[9,9],[8,6]])
        self.assertEqual(solve([[1,2,3],[4,5,6],[7,8,9]]), [[9]])

    def test_2374(self):
        solve = load_solution(2374)().edgeScore
        self.assertEqual(solve([1,0,0,0,0,7,7,5]), 7)
        self.assertEqual(solve([2,0,0,2]), 0)

    def test_2375(self):
        solve = load_solution(2375)().smallestNumber
        self.assertEqual(solve('IIIDIDDD'), '123549876')
        self.assertEqual(solve('DDD'), '4321')
        self.assertEqual(solve('I'), '12')

    def test_2376(self):
        solve = load_solution(2376)().countSpecialNumbers
        total = 0
        for value in range(1,501):
            s = str(value)
            total += len(s) == len(set(s))
            self.assertEqual(solve(value), total)
        self.assertEqual(solve(135), 110)

    def test_2379(self):
        solve = load_solution(2379)().minimumRecolors
        self.assertEqual(solve('WBBWWBBWBW',7), 3)
        self.assertEqual(solve('WBWBBBW',2), 0)

    def test_2380(self):
        solve = load_solution(2380)().secondsToRemoveOccurrences
        for chars in product('01',repeat=8):
            s = ''.join(chars)
            updated = s
            seconds = 0
            while '01' in updated:
                updated = updated.replace('01','10')
                seconds += 1
            self.assertEqual(solve(s), seconds)
