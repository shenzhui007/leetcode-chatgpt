import unittest
from tests.helpers import load_solution


class Batch1771To1780Tests(unittest.TestCase):
    def test_1771(self):
        solve=load_solution(1771)().longestPalindrome
        self.assertEqual(solve('cacb','cbba'),5)
        self.assertEqual(solve('ab','ab'),3)
        self.assertEqual(solve('aa','bb'),0)
    def test_1773(self):
        solve=load_solution(1773)().countMatches
        items=[['phone','blue','pixel'],['computer','silver','phone'],['phone','gold','iphone']]
        self.assertEqual(solve(items,'color','silver'),1)
        self.assertEqual(solve(items,'type','phone'),2)
    def test_1774(self):
        solve=load_solution(1774)().closestCost
        self.assertEqual(solve([1,7],[3,4],10),10)
        self.assertEqual(solve([2,3],[4,5,100],18),17)
        self.assertEqual(solve([3,10],[2,5],9),8)
    def test_1775(self):
        solve=load_solution(1775)().minOperations
        self.assertEqual(solve([1,2,3,4,5,6],[1,1,2,2,2,2]),3)
        self.assertEqual(solve([1]*7,[6]),-1)
        self.assertEqual(solve([6,6],[1]),3)
    def test_1776(self):
        solve=load_solution(1776)().getCollisionTimes
        self.assertEqual(solve([[1,2],[2,1],[4,3],[7,2]]),[1.0,-1.0,3.0,-1.0])
        for actual, expected in zip(solve([[3,4],[5,4],[6,3],[9,1]]),[2.0,1.0,1.5,-1.0]):
            self.assertAlmostEqual(actual,expected)
    def test_1779(self):
        solve=load_solution(1779)().nearestValidPoint
        self.assertEqual(solve(3,4,[[1,2],[3,1],[2,4],[2,3],[4,4]]),2)
        self.assertEqual(solve(3,4,[[2,3]]),-1)
    def test_1780(self):
        solve=load_solution(1780)().checkPowersOfThree
        self.assertTrue(solve(12))
        self.assertTrue(solve(91))
        self.assertFalse(solve(21))
