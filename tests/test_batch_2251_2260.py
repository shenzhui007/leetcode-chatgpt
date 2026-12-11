import unittest
from tests.helpers import load_solution


class Batch2251To2260Tests(unittest.TestCase):
    def test_2251(self):
        solve = load_solution(2251)().fullBloomFlowers
        self.assertEqual(solve([[1,6],[3,7],[9,12],[4,13]],[2,3,7,11]), [1,2,2,2])
        self.assertEqual(solve([[1,10],[3,3]],[3,3,2]), [2,2,1])

    def test_2255(self):
        solve = load_solution(2255)().countPrefixes
        self.assertEqual(solve(['a','b','c','ab','bc','abc'],'abc'), 3)
        self.assertEqual(solve(['a','a'],'aa'), 2)

    def test_2256(self):
        solve = load_solution(2256)().minimumAverageDifference
        self.assertEqual(solve([2,5,3,9,5,3]), 3)
        self.assertEqual(solve([0]), 0)

    def test_2257(self):
        solve = load_solution(2257)().countUnguarded
        self.assertEqual(solve(4,6,[[0,0],[1,1],[2,3]],[[0,1],[2,2],[1,4]]), 7)
        self.assertEqual(solve(3,3,[[1,1]],[[0,1],[1,0],[2,1],[1,2]]), 4)

    def test_2258(self):
        solve = load_solution(2258)().maximumMinutes
        self.assertEqual(solve([[0,2,0,0,0,0,0],[0,0,0,2,2,1,0],[0,2,0,0,1,2,0],
                                [0,0,2,2,2,0,2],[0,0,0,0,0,0,0]]), 3)
        self.assertEqual(solve([[0,0,0,0],[0,1,2,0],[0,2,0,0]]), -1)
        self.assertEqual(solve([[0,0,0],[2,2,0],[1,2,0]]), 10**9)
        self.assertEqual(solve([[0,0],[0,0]]), 10**9)

    def test_2259(self):
        solve = load_solution(2259)().removeDigit
        self.assertEqual(solve('1231','1'), '231')
        self.assertEqual(solve('551','5'), '51')
        self.assertEqual(solve('123','3'), '12')

    def test_2260(self):
        solve = load_solution(2260)().minimumCardPickup
        self.assertEqual(solve([3,4,2,3,4,7]), 4)
        self.assertEqual(solve([1,0,5,3]), -1)
        self.assertEqual(solve([1,1,1]), 2)
