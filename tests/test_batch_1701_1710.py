import unittest
from tests.helpers import load_solution


class Batch1701To1710Tests(unittest.TestCase):
    def test_1701(self):
        self.assertEqual(load_solution(1701)().averageWaitingTime([[1,2],[2,5],[4,3]]), 5)
    def test_1702(self):
        solve=load_solution(1702)().maximumBinaryString
        self.assertEqual(solve('000110'),'111011')
        self.assertEqual(solve('01'),'01')
    def test_1703(self):
        solve=load_solution(1703)().minMoves
        self.assertEqual(solve([1,0,0,1,0,1],2),1)
        self.assertEqual(solve([1,0,0,0,0,0,1,1],3),5)
        self.assertEqual(solve([1,1,0,1],1),0)
    def test_1704(self):
        solve=load_solution(1704)().halvesAreAlike
        self.assertTrue(solve('book'))
        self.assertFalse(solve('textbook'))
    def test_1705(self):
        solve=load_solution(1705)().eatenApples
        self.assertEqual(solve([1,2,3,5,2],[3,2,1,4,2]),7)
        self.assertEqual(solve([3,0,0,0,0,2],[3,0,0,0,0,2]),5)
    def test_1706(self):
        solve=load_solution(1706)().findBall
        self.assertEqual(solve([[1,1,1,-1,-1],[1,1,1,-1,-1],[-1,-1,-1,1,1],[1,1,1,1,-1],[-1,-1,-1,-1,-1]]),[1,-1,-1,-1,-1])
        self.assertEqual(solve([[-1]]),[-1])
    def test_1707(self):
        solve=load_solution(1707)().maximizeXor
        values=[0,1,2,3,4,10**9]
        queries=[[x,m] for x in (0,3,5,10**9) for m in (0,1,4,10**9)]
        self.assertEqual(solve(values,queries),[max((x^v for v in values if v<=m),default=-1) for x,m in queries])
    def test_1710(self):
        self.assertEqual(load_solution(1710)().maximumUnits([[1,3],[2,2],[3,1]],4),8)
