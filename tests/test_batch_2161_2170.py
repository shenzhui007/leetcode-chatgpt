from itertools import combinations, product
import unittest
from tests.helpers import load_solution


class Batch2161To2170Tests(unittest.TestCase):
    def test_2161(self):
        solve = load_solution(2161)().pivotArray
        self.assertEqual(solve([9,12,5,10,14,3,10],10), [9,5,3,10,10,12,14])
        self.assertEqual(solve([-3,4,3,2],2), [-3,2,4,3])

    def test_2162(self):
        solve = load_solution(2162)().minCostSetTime
        self.assertEqual(solve(1,2,1,600), 6)
        self.assertEqual(solve(0,1,2,76), 6)
        self.assertEqual(solve(9,3,1,6039), 4)

    def test_2163(self):
        solve = load_solution(2163)().minimumDifference
        for values in product((1,2,3),repeat=6):
            expected = min(a+b-c-d for a,b,c,d in combinations(values,4))
            self.assertEqual(solve(list(values)), expected)

    def test_2164(self):
        solve = load_solution(2164)().sortEvenOdd
        self.assertEqual(solve([4,1,2,3]), [2,3,4,1])
        self.assertEqual(solve([2,1]), [2,1])

    def test_2165(self):
        solve = load_solution(2165)().smallestNumber
        self.assertEqual(solve(310), 103)
        self.assertEqual(solve(-7605), -7650)
        self.assertEqual(solve(0), 0)

    def test_2166(self):
        bits = load_solution(2166,'Bitset')(5)
        bits.fix(3)
        bits.fix(1)
        bits.flip()
        self.assertEqual(bits.toString(), '10101')
        self.assertEqual(bits.count(), 3)
        self.assertTrue(bits.one())
        self.assertFalse(bits.all())
        bits.unfix(0)
        bits.unfix(0)
        self.assertEqual(bits.toString(), '00101')
        bits.flip()
        self.assertEqual(bits.count(), 3)

    def test_2167(self):
        solve = load_solution(2167)().minimumTime
        self.assertEqual(solve('1100101'), 5)
        self.assertEqual(solve('0010'), 2)
        self.assertEqual(solve('000000'), 0)
        self.assertEqual(solve('111111'), 6)

    def test_2169(self):
        solve = load_solution(2169)().countOperations
        self.assertEqual(solve(2,3), 3)
        self.assertEqual(solve(10,10), 1)
        self.assertEqual(solve(0,10), 0)

    def test_2170(self):
        solve = load_solution(2170)().minimumOperations
        self.assertEqual(solve([3,1,3,2,4,3]), 3)
        self.assertEqual(solve([1,2,2,2,2]), 2)
        self.assertEqual(solve([1,1,1,1,1]), 2)
        self.assertEqual(solve([1]), 0)
