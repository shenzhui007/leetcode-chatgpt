from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2391To2400Tests(unittest.TestCase):
    def test_2391(self):
        solve = load_solution(2391)().garbageCollection
        self.assertEqual(solve(['G','P','GP','GG'],[2,4,3]), 21)
        self.assertEqual(solve(['MMM','PGM','GP'],[3,10]), 37)

    def test_2392(self):
        solve = load_solution(2392)().buildMatrix
        rows,cols = [[1,2],[3,2]],[[2,1],[3,2]]
        result = solve(3,rows,cols)
        place = {v:(r,c) for r,row in enumerate(result) for c,v in enumerate(row) if v}
        self.assertEqual(set(place), {1,2,3})
        self.assertTrue(all(place[a][0] < place[b][0] for a,b in rows))
        self.assertTrue(all(place[a][1] < place[b][1] for a,b in cols))
        self.assertEqual(solve(3,[[1,2],[2,3],[3,1]],[[2,1]]), [])

    def test_2395(self):
        solve = load_solution(2395)().findSubarrays
        self.assertTrue(solve([4,2,4]))
        self.assertFalse(solve([1,2,3,4,5]))
        self.assertTrue(solve([0,0,0]))

    def test_2396(self):
        solve = load_solution(2396)().isStrictlyPalindromic
        self.assertFalse(solve(4))
        self.assertFalse(solve(9))

    def test_2397(self):
        solve = load_solution(2397)().maximumRows
        self.assertEqual(solve([[0,0,0],[1,0,1],[0,1,1],[0,0,1]],2), 3)
        self.assertEqual(solve([[1],[0]],1), 2)

    def test_2398(self):
        solve = load_solution(2398)().maximumRobots
        self.assertEqual(solve([3,6,1,3,4],[2,1,3,4,5],25), 3)
        self.assertEqual(solve([11,12,19],[10,8,7],19), 0)
        for charges in product(range(1,4), repeat=4):
            costs = [1,3,2,1]
            for budget in (2,7,12,21):
                best = 0
                for a in range(4):
                    for b in range(a+1,5):
                        if max(charges[a:b]) + (b-a)*sum(costs[a:b]) <= budget:
                            best = max(best,b-a)
                self.assertEqual(solve(charges,costs,budget), best)

    def test_2399(self):
        solve = load_solution(2399)().checkDistances
        table = [1,3,0] + [0]*23
        self.assertTrue(solve('abaccb',table))
        self.assertFalse(solve('aa',[1]+[0]*25))

    def test_2400(self):
        solve = load_solution(2400)().numberOfWays
        self.assertEqual(solve(1,2,3), 3)
        self.assertEqual(solve(2,5,10), 0)
        self.assertEqual(solve(2,1,3), 3)
