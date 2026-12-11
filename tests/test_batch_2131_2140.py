from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2131To2140Tests(unittest.TestCase):
    def test_2131(self):
        solve = load_solution(2131)().longestPalindrome
        self.assertEqual(solve(['lc','cl','gg']), 6)
        self.assertEqual(solve(['ab','ty','yt','lc','cl','ab']), 8)
        self.assertEqual(solve(['cc','ll','xx']), 2)

    def test_2132(self):
        solve = load_solution(2132)().possibleToStamp
        for bits in product((0,1), repeat=6):
            grid = [list(bits[:3]), list(bits[3:])]
            for h, w in product((1,2,3), repeat=2):
                covered = set()
                for top in range(3-h):
                    for left in range(4-w):
                        area = {(i,j) for i in range(top,top+h) for j in range(left,left+w)}
                        if all(grid[i][j] == 0 for i,j in area):
                            covered.update(area)
                self.assertEqual(solve(grid,h,w),
                                 all(grid[i][j] or (i,j) in covered for i in range(2) for j in range(3)))

    def test_2133(self):
        solve = load_solution(2133)().checkValid
        self.assertTrue(solve([[1,2,3],[3,1,2],[2,3,1]]))
        self.assertFalse(solve([[1,2],[1,2]]))

    def test_2134(self):
        solve = load_solution(2134)().minSwaps
        self.assertEqual(solve([0,1,0,1,1,0,0]), 1)
        self.assertEqual(solve([1,1,0,0,1]), 0)
        self.assertEqual(solve([0,0,0]), 0)

    def test_2135(self):
        solve = load_solution(2135)().wordCount
        self.assertEqual(solve(['ant','act','tack'], ['tack','act','acti']), 2)
        self.assertEqual(solve(['ab','a'], ['abc','abcd']), 1)

    def test_2136(self):
        solve = load_solution(2136)().earliestFullBloom
        self.assertEqual(solve([1,4,3], [2,3,1]), 9)
        self.assertEqual(solve([1,2,3,2], [2,1,2,1]), 9)

    def test_2138(self):
        solve = load_solution(2138)().divideString
        self.assertEqual(solve('abcdefghi',3,'x'), ['abc','def','ghi'])
        self.assertEqual(solve('abcdefghij',3,'x'), ['abc','def','ghi','jxx'])

    def test_2139(self):
        solve = load_solution(2139)().minMoves
        self.assertEqual(solve(5,0), 4)
        self.assertEqual(solve(19,2), 7)
        self.assertEqual(solve(10,4), 4)

    def test_2140(self):
        solve = load_solution(2140)().mostPoints
        self.assertEqual(solve([[3,2],[4,3],[4,4],[2,5]]), 5)
        self.assertEqual(solve([[1,1],[2,2],[3,3],[4,4],[5,5]]), 7)
