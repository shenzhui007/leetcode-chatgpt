import itertools
import unittest
from tests.helpers import load_solution


class Batch1901To1910Tests(unittest.TestCase):
    def test_1901(self):
        solve=load_solution(1901)().findPeakGrid
        for mat in [[[1,4],[3,2]],[[10,20,15],[21,30,14],[7,16,32]],[[5]]]:
            r,c=solve(mat)
            for a,b in [(r-1,c),(r+1,c),(r,c-1),(r,c+1)]:
                if 0<=a<len(mat) and 0<=b<len(mat[0]):
                    self.assertGreater(mat[r][c],mat[a][b])
    def test_1903(self):
        solve=load_solution(1903)().largestOddNumber
        self.assertEqual(solve('52'),'5')
        self.assertEqual(solve('4206'),'')
    def test_1904(self):
        solve=load_solution(1904)().numberOfRounds
        self.assertEqual(solve('12:01','12:44'),1)
        self.assertEqual(solve('20:00','06:00'),40)
        self.assertEqual(solve('00:01','00:02'),0)
    def test_1905(self):
        solve=load_solution(1905)().countSubIslands
        self.assertEqual(solve([[1,1,1],[0,1,1],[0,0,0]],[[1,0,1],[0,1,1],[1,0,1]]),1)
        self.assertEqual(solve([[1,1],[1,1]],[[1,1],[1,1]]),1)
    def test_1906(self):
        solve=load_solution(1906)().minDifference
        self.assertEqual(solve([1,3,4,8],[[0,1],[1,2],[2,3],[0,3]]),[2,1,4,1])
        self.assertEqual(solve([2,2,2],[[0,2]]),[-1])
    def test_1909(self):
        solve=load_solution(1909)().canBeIncreasing
        for arr in itertools.product(range(1,4), repeat=5):
            expected=any(all(a<b for a,b in zip(arr[:i]+arr[i+1:],(arr[:i]+arr[i+1:])[1:])) for i in range(len(arr)))
            self.assertEqual(solve(list(arr)),expected)
    def test_1910(self):
        solve=load_solution(1910)().removeOccurrences
        self.assertEqual(solve('daabcbaabcbc','abc'),'dab')
        self.assertEqual(solve('axxxxyyyyb','xy'),'ab')
        for chars in itertools.product('ab',repeat=8):
            s=''.join(chars)
            for p in ['aa','ab','aba']:
                t=s
                while p in t:
                    t=t.replace(p,'',1)
                self.assertEqual(solve(s,p),t)
