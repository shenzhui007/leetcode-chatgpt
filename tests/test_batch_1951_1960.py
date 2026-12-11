import itertools
import unittest
from tests.helpers import load_solution


class Batch1951To1960Tests(unittest.TestCase):
    def test_1952(self):
        solve=load_solution(1952)().isThree
        self.assertTrue(solve(4)); self.assertFalse(solve(16))
        self.assertTrue(solve(49))
    def test_1953(self):
        solve=load_solution(1953)().numberOfWeeks
        self.assertEqual(solve([1,2,3]),6)
        self.assertEqual(solve([5,2,1]),7)
    def test_1954(self):
        solve=load_solution(1954)().minimumPerimeter
        self.assertEqual(solve(1),8)
        self.assertEqual(solve(13),16)
        self.assertEqual(solve(1000000000),5040)
    def test_1955(self):
        solve=load_solution(1955)().countSpecialSubsequences
        self.assertEqual(solve([0,1,2,2]),3)
        self.assertEqual(solve([2,2,0,0]),0)
        self.assertEqual(solve([0,1,2,0,1,2]),7)
    def test_1957(self):
        solve=load_solution(1957)().makeFancyString
        self.assertEqual(solve('leeetcode'),'leetcode')
        self.assertEqual(solve('aaabaaaa'),'aabaa')
    def test_1958(self):
        solve=load_solution(1958)().checkMove
        board=[list('........') for _ in range(8)]
        board[2][3]='W';board[3][3]='B'
        self.assertTrue(solve(board,1,3,'B'))
        self.assertFalse(solve(board,0,0,'B'))
    def test_1959(self):
        solve=load_solution(1959)().minSpaceWastedKResizing
        self.assertEqual(solve([10,20],0),10)
        self.assertEqual(solve([10,20,30],1),10)
        self.assertEqual(solve([10,20,15,30,20],2),15)
    def test_1960(self):
        solve=load_solution(1960)().maxProduct
        self.assertEqual(solve('ababbb'),9)
        self.assertEqual(solve('zaaaxbbby'),9)
        for chars in itertools.product('ab',repeat=8):
            s=''.join(chars)
            intervals=[(i,j) for i in range(len(s)) for j in range(i+1,len(s)+1,2) if s[i:j]==s[i:j][::-1]]
            best=max((j-i)*(b-a) for i,j in intervals for a,b in intervals if j<=a)
            self.assertEqual(solve(s),best)
