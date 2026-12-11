from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2401To2410Tests(unittest.TestCase):
    def test_2401(self):
        solve = load_solution(2401)().longestNiceSubarray
        self.assertEqual(solve([1,3,8,48,10]), 3)
        self.assertEqual(solve([3,1,5,11,13]), 1)

    def test_2402(self):
        solve = load_solution(2402)().mostBooked
        self.assertEqual(solve(2,[[0,10],[1,5],[2,7],[3,4]]), 0)
        self.assertEqual(solve(3,[[1,20],[2,10],[3,5],[4,9],[6,8]]), 1)
        self.assertEqual(solve(2,[[0,4],[1,4],[2,3]]), 0)

    def test_2404(self):
        solve = load_solution(2404)().mostFrequentEven
        self.assertEqual(solve([0,1,2,2,4,4,1]), 2)
        self.assertEqual(solve([29,47,21,41,13,37,25,7]), -1)

    def test_2405(self):
        solve = load_solution(2405)().partitionString
        self.assertEqual(solve('abacaba'), 4)
        self.assertEqual(solve('ssssss'), 6)

    def test_2406(self):
        solve = load_solution(2406)().minGroups
        self.assertEqual(solve([[5,10],[6,8],[1,5],[2,3],[1,10]]), 3)
        self.assertEqual(solve([[1,2],[2,3],[3,4]]), 2)

    def test_2407(self):
        solve = load_solution(2407)().lengthOfLIS
        self.assertEqual(solve([4,2,1,4,3,4,5,8,15],3), 5)
        for values in product(range(1,5),repeat=4):
            for limit in (1,2,3):
                dp = []
                for i,value in enumerate(values):
                    dp.append(1+max((dp[j] for j in range(i) if 0<value-values[j]<=limit),default=0))
                self.assertEqual(solve(values,limit),max(dp))

    def test_2408(self):
        table = load_solution(2408,'SQL')(['one','two'],[1,2])
        self.assertFalse(table.ins('one',['x','y']))
        self.assertFalse(table.ins('unknown',['x']))
        self.assertTrue(table.ins('one',['alpha']))
        self.assertEqual(table.sel('one',1,1),'alpha')
        self.assertEqual(table.sel('one',1,2),'<null>')
        table.rmv('one',1)
        table.rmv('unknown',1)
        self.assertTrue(table.ins('one',['beta']))
        self.assertEqual(table.sel('one',1,1),'<null>')
        self.assertEqual(table.exp('one'),['2,beta'])
        self.assertEqual(table.exp('unknown'),[])

    def test_2409(self):
        solve = load_solution(2409)().countDaysTogether
        self.assertEqual(solve('08-15','08-18','08-16','08-19'), 3)
        self.assertEqual(solve('02-28','03-01','02-28','03-01'), 2)
        self.assertEqual(solve('01-01','01-05','01-06','01-07'), 0)

    def test_2410(self):
        solve = load_solution(2410)().matchPlayersAndTrainers
        self.assertEqual(solve([4,7,9],[8,2,5,8]), 2)
        self.assertEqual(solve([1,1,1],[10]), 1)
