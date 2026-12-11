import unittest
from tests.helpers import load_solution


class Batch2351To2360Tests(unittest.TestCase):
    def test_2351(self):
        solve = load_solution(2351)().repeatedCharacter
        self.assertEqual(solve('abccbaacz'), 'c')
        self.assertEqual(solve('abcdd'), 'd')

    def test_2352(self):
        solve = load_solution(2352)().equalPairs
        self.assertEqual(solve([[3,2,1],[1,7,6],[2,7,7]]), 1)
        self.assertEqual(solve([[1,1],[1,1]]), 4)

    def test_2353(self):
        ratings = load_solution(2353,'FoodRatings')(['kimchi','miso','sushi','moussaka','ramen','bulgogi'],
                     ['korean','japanese','japanese','greek','japanese','korean'], [9,12,8,15,14,7])
        self.assertEqual(ratings.highestRated('japanese'), 'ramen')
        ratings.changeRating('sushi',16)
        self.assertEqual(ratings.highestRated('japanese'), 'sushi')
        ratings.changeRating('ramen',16)
        self.assertEqual(ratings.highestRated('japanese'), 'ramen')
        ratings.changeRating('ramen',1)
        self.assertEqual(ratings.highestRated('japanese'), 'sushi')

    def test_2354(self):
        solve = load_solution(2354)().countExcellentPairs
        self.assertEqual(solve([1,2,3,1],3), 5)
        self.assertEqual(solve([5,1,1],10), 0)

    def test_2357(self):
        solve = load_solution(2357)().minimumOperations
        self.assertEqual(solve([1,5,0,3,5]), 3)
        self.assertEqual(solve([0]), 0)

    def test_2358(self):
        solve = load_solution(2358)().maximumGroups
        self.assertEqual(solve([10,6,12,7,3,5]), 3)
        self.assertEqual(solve([8,8]), 1)
        self.assertEqual(solve([8]*9), 3)

    def test_2359(self):
        solve = load_solution(2359)().closestMeetingNode
        self.assertEqual(solve([2,2,3,-1],0,1), 2)
        self.assertEqual(solve([1,0],0,1), 0)
        self.assertEqual(solve([-1,-1],0,1), -1)
        self.assertEqual(solve(list(range(1,3000)) + [-1],0,1), 1)

    def test_2360(self):
        solve = load_solution(2360)().longestCycle
        self.assertEqual(solve([3,3,4,2,3]), 3)
        self.assertEqual(solve([2,-1,3,1]), -1)
        self.assertEqual(solve([1,0,3,4,2]), 3)
