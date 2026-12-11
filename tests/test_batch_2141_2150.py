import unittest
from tests.helpers import load_solution


class Batch2141To2150Tests(unittest.TestCase):
    def test_2141(self):
        solve = load_solution(2141)().maxRunTime
        self.assertEqual(solve(2,[3,3,3]), 4)
        self.assertEqual(solve(2,[1,1,1,1]), 2)
        self.assertEqual(solve(2,[100,3,4]), 7)

    def test_2144(self):
        solve = load_solution(2144)().minimumCost
        self.assertEqual(solve([1,2,3]), 5)
        self.assertEqual(solve([6,5,7,9,2,2]), 23)

    def test_2145(self):
        solve = load_solution(2145)().numberOfArrays
        self.assertEqual(solve([1,-3,4],1,6), 2)
        self.assertEqual(solve([4,-7,2],3,6), 0)
        self.assertEqual(solve([0],1,6), 6)

    def test_2146(self):
        solve = load_solution(2146)().highestRankedKItems
        grid = [[1,2,0,1],[1,3,0,1],[0,2,5,1]]
        self.assertEqual(solve(grid,[2,5],[0,0],3), [[0,1],[1,1],[2,1]])
        self.assertEqual(solve(grid,[2,5],[0,3],2), [[2,2],[2,1]])
        self.assertEqual(solve([[3]],[2,5],[0,0],1), [[0,0]])

    def test_2147(self):
        solve = load_solution(2147)().numberOfWays
        self.assertEqual(solve('SSPPSPS'), 3)
        self.assertEqual(solve('PPSPSP'), 1)
        self.assertEqual(solve('S'), 0)
        self.assertEqual(solve('SSPSSPPSS'), 6)

    def test_2148(self):
        solve = load_solution(2148)().countElements
        self.assertEqual(solve([11,7,2,15]), 2)
        self.assertEqual(solve([-3,3,3,90]), 2)
        self.assertEqual(solve([1,1]), 0)

    def test_2149(self):
        solve = load_solution(2149)().rearrangeArray
        self.assertEqual(solve([3,1,-2,-5,2,-4]), [3,-2,1,-5,2,-4])
        self.assertEqual(solve([-1,1]), [1,-1])

    def test_2150(self):
        solve = load_solution(2150)().findLonely
        self.assertEqual(set(solve([10,6,5,8])), {10,8})
        self.assertEqual(set(solve([1,3,5,3])), {1,5})
