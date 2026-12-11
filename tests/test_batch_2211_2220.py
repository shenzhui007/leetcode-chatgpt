from itertools import groupby, product
import unittest
from tests.helpers import load_solution


class Batch2211To2220Tests(unittest.TestCase):
    def test_2211(self):
        solve = load_solution(2211)().countCollisions
        self.assertEqual(solve('RLRSLL'), 5)
        self.assertEqual(solve('LLRR'), 0)
        self.assertEqual(solve('SSRSSRLLRSLLRSRSSRLRRRRLLRRLSSRR'), 20)

    def test_2212(self):
        solve = load_solution(2212)().maximumBobPoints
        alice = [1,1,0,1,0,0,2,1,0,1,2,0]
        chosen = solve(9,alice)
        self.assertEqual(sum(chosen), 9)
        self.assertEqual(sum(i for i,x in enumerate(chosen) if x > alice[i]), 47)

    def test_2213(self):
        solve = load_solution(2213)().longestRepeating
        self.assertEqual(solve('babacc','bcb',[1,3,3]), [3,3,4])
        for letters in product('ab', repeat=5):
            indices = [4,3,1,0,2,4,3]
            changes = 'abbaaba'
            current = list(letters)
            expected = []
            for index,char in zip(indices,changes):
                current[index] = char
                expected.append(max(sum(1 for _ in run) for _,run in groupby(current)))
            self.assertEqual(solve(''.join(letters),changes,indices), expected)

    def test_2215(self):
        solve = load_solution(2215)().findDifference
        self.assertEqual(list(map(set,solve([1,2,3],[2,4,6]))), [{1,3},{4,6}])
        self.assertEqual(list(map(set,solve([1,2,3,3],[1,1,2,2]))), [{3},set()])

    def test_2216(self):
        solve = load_solution(2216)().minDeletion
        self.assertEqual(solve([1,1,2,3,5]), 1)
        self.assertEqual(solve([1,1,2,2,3,3]), 2)
        self.assertEqual(solve([2]), 1)

    def test_2217(self):
        solve = load_solution(2217)().kthPalindrome
        self.assertEqual(solve([1,2,3,4,5,90],3), [101,111,121,131,141,999])
        self.assertEqual(solve([2,4,6],4), [1111,1331,1551])
        self.assertEqual(solve([9,10],1), [9,-1])

    def test_2218(self):
        solve = load_solution(2218)().maxValueOfCoins
        self.assertEqual(solve([[1,100,3],[7,8,9]],2), 101)
        self.assertEqual(solve([[1],[2],[3]],3), 6)

    def test_2220(self):
        solve = load_solution(2220)().minBitFlips
        self.assertEqual(solve(10,7), 3)
        self.assertEqual(solve(3,4), 3)
        self.assertEqual(solve(0,0), 0)
