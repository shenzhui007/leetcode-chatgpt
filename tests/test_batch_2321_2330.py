import unittest
from tests.helpers import linked_list, load_solution


class Batch2321To2330Tests(unittest.TestCase):
    def test_2321(self):
        solve = load_solution(2321)().maximumsSplicedArray
        self.assertEqual(solve([60,60,60],[10,90,10]), 210)
        self.assertEqual(solve([20,40,20,70,30],[50,20,50,40,20]), 220)
        self.assertEqual(solve([7,11,13],[1,1,1]), 31)

    def test_2322(self):
        solve = load_solution(2322)().minimumScore
        self.assertEqual(solve([1,5,5,4,11],[[0,1],[1,2],[1,3],[3,4]]), 9)
        self.assertEqual(solve([5,5,2,4,4,2],[[0,1],[1,2],[5,2],[4,3],[1,3]]), 0)
        self.assertEqual(solve([1,2,3],[[0,1],[1,2]]), 2)

    def test_2325(self):
        solve = load_solution(2325)().decodeMessage
        self.assertEqual(solve('the quick brown fox jumps over the lazy dog','vkbs bs t suepuv'),
                         'this is a secret')

    def test_2326(self):
        solve = load_solution(2326)().spiralMatrix
        self.assertEqual(solve(3,5,linked_list([3,0,2,6,8,1,7,9,4,2,5,5,0])),
                         [[3,0,2,6,8],[5,0,-1,-1,1],[5,2,4,9,7]])
        self.assertEqual(solve(1,4,linked_list([0,1,2])), [[0,1,2,-1]])

    def test_2327(self):
        solve = load_solution(2327)().peopleAwareOfSecret
        self.assertEqual(solve(6,2,4), 5)
        self.assertEqual(solve(4,1,3), 6)
        self.assertEqual(solve(3,2,3), 2)

    def test_2328(self):
        solve = load_solution(2328)().countPaths
        self.assertEqual(solve([[1,1],[3,4]]), 8)
        self.assertEqual(solve([[1],[2]]), 3)
        self.assertEqual(solve([[5,5],[5,5]]), 4)
