from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2301To2310Tests(unittest.TestCase):
    def test_2301(self):
        solve = load_solution(2301)().matchReplacement
        self.assertTrue(solve('fool3e7bar','leet',[['e','3'],['t','7'],['t','8']]))
        self.assertFalse(solve('fooleetbar','f00l',[['o','0']]))
        self.assertFalse(solve('c','a',[['a','b'],['b','c']]))
        self.assertTrue(solve('xa','a',[]))

    def test_2302(self):
        solve = load_solution(2302)().countSubarrays
        self.assertEqual(solve([2,1,4,3,5],10), 6)
        self.assertEqual(solve([1,1,1],5), 5)
        self.assertEqual(solve([3,2],1), 0)

    def test_2303(self):
        solve = load_solution(2303)().calculateTax
        self.assertAlmostEqual(solve([[3,50],[7,10],[12,25]],10), 2.65)
        self.assertAlmostEqual(solve([[1,0],[4,25],[5,50]],2), 0.25)
        self.assertEqual(solve([[2,50]],0), 0)

    def test_2304(self):
        solve = load_solution(2304)().minPathCost
        self.assertEqual(solve([[5,3],[4,0],[2,1]],[[9,8],[1,5],[10,12],[18,6],[2,4],[14,3]]), 17)
        self.assertEqual(solve([[0,1],[2,3]],[[0,1],[1,0],[1,0],[0,1]]), 2)

    def test_2305(self):
        solve = load_solution(2305)().distributeCookies
        self.assertEqual(solve([8,15,10,20,8],2), 31)
        self.assertEqual(solve([6,1,3,2,2,4,1,2],3), 7)
        for bags in product(range(1,4),repeat=4):
            expected = min(max(sum(v for v,child in zip(bags,assignment) if child==who) for who in range(3))
                           for assignment in product(range(3),repeat=4))
            self.assertEqual(solve(bags,3), expected)

    def test_2306(self):
        solve = load_solution(2306)().distinctNames
        self.assertEqual(solve(['coffee','donuts','time','toffee']), 6)
        self.assertEqual(solve(['lack','back']), 0)

    def test_2309(self):
        solve = load_solution(2309)().greatestLetter
        self.assertEqual(solve('lEeTcOdE'), 'E')
        self.assertEqual(solve('arRAzFif'), 'R')
        self.assertEqual(solve('AbCdEfGhIjK'), '')

    def test_2310(self):
        solve = load_solution(2310)().minimumNumbers
        self.assertEqual(solve(58,9), 2)
        self.assertEqual(solve(37,2), -1)
        self.assertEqual(solve(0,7), 0)
        self.assertEqual(solve(40,0), 1)
