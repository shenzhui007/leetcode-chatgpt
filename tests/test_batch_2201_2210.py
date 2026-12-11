from itertools import combinations, product
import unittest
from tests.helpers import load_solution


class Batch2201To2210Tests(unittest.TestCase):
    def test_2201(self):
        solve = load_solution(2201)().digArtifacts
        self.assertEqual(solve(2,[[0,0,0,0],[0,1,1,1]],[[0,0],[0,1]]), 1)
        self.assertEqual(solve(2,[[0,0,0,0],[0,1,1,1]],[[0,0],[0,1],[1,1]]), 2)

    def test_2202(self):
        solve = load_solution(2202)().maximumTop
        self.assertEqual(solve([5,2,2,4,0,6],4), 5)
        self.assertEqual(solve([2],1), -1)
        self.assertEqual(solve([2],2), 2)
        self.assertEqual(solve([4,8],0), 4)
        self.assertEqual(solve([4,8],2), 4)
        self.assertEqual(solve([4,8],3), 8)

    def test_2203(self):
        solve = load_solution(2203)().minimumWeight
        self.assertEqual(solve(4,[[0,2,2],[1,2,3],[2,3,4],[0,3,10],[1,3,10]],0,1,3), 9)
        self.assertEqual(solve(3,[[0,2,1]],0,1,2), -1)

    def test_2206(self):
        solve = load_solution(2206)().divideArray
        self.assertTrue(solve([3,2,3,2,2,2]))
        self.assertFalse(solve([1,2,3,4]))

    def test_2207(self):
        solve = load_solution(2207)().maximumSubsequenceCount
        self.assertEqual(solve('abdcdbc','ac'), 4)
        self.assertEqual(solve('aaaa','aa'), 10)

    def test_2208(self):
        solve = load_solution(2208)().halveArray
        self.assertEqual(solve([5,19,8,1]), 3)
        self.assertEqual(solve([3,8,20]), 3)
        self.assertEqual(solve([1]*10), 10)

    def test_2209(self):
        solve = load_solution(2209)().minimumWhiteTiles
        for bits in product('01',repeat=5):
            for count,length in product(range(1,4),repeat=2):
                expected = sum(x == '1' for x in bits)
                for starts in combinations(range(len(bits)), count):
                    covered = {i for start in starts for i in range(start,start+length)}
                    expected = min(expected,sum(x == '1' and i not in covered for i,x in enumerate(bits)))
                self.assertEqual(solve(''.join(bits),count,length), expected)

    def test_2210(self):
        solve = load_solution(2210)().countHillValley
        self.assertEqual(solve([2,4,1,1,6,5]), 3)
        self.assertEqual(solve([6,6,5,5,4,1]), 0)
