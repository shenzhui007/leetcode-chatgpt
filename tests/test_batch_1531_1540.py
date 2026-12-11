import unittest
from tests.helpers import load_solution


class Batch1531To1540Tests(unittest.TestCase):
    def test_1531(self):
        solve = load_solution(1531)().getLengthOfOptimalCompression
        self.assertEqual(solve('aaabcccd', 2), 4)
        self.assertEqual(solve('aabbaa', 2), 2)
        self.assertEqual(solve('a' * 100, 1), 3)
        self.assertEqual(solve('abc', 3), 0)

    def test_1534(self):
        self.assertEqual(load_solution(1534)().countGoodTriplets([3, 0, 1, 1, 9, 7], 7, 2, 3), 4)

    def test_1535(self):
        solve = load_solution(1535)().getWinner
        self.assertEqual(solve([2, 1, 5, 4, 6, 7, 3], 2), 5)
        self.assertEqual(solve([3, 2, 1], 10**9), 3)

    def test_1536(self):
        solve = load_solution(1536)().minSwaps
        self.assertEqual(solve([[0, 0, 1], [1, 1, 0], [1, 0, 0]]), 3)
        self.assertEqual(solve([[1, 1], [1, 1]]), -1)

    def test_1537(self):
        solve = load_solution(1537)().maxSum
        self.assertEqual(solve([2, 4, 5, 8, 10], [4, 6, 8, 9]), 30)
        self.assertEqual(solve([1, 2], [3, 4]), 7)

    def test_1539(self):
        solve = load_solution(1539)().findKthPositive
        self.assertEqual(solve([2, 3, 4, 7, 11], 5), 9)
        self.assertEqual(solve([1, 2, 3, 4], 2), 6)

    def test_1540(self):
        solve = load_solution(1540)().canConvertString
        self.assertTrue(solve('aa', 'bb', 27))
        self.assertFalse(solve('aa', 'bb', 26))
        self.assertTrue(solve('z', 'a', 1))
