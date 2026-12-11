import unittest
from tests.helpers import load_solution


class Batch1761To1770Tests(unittest.TestCase):
    def test_1761(self):
        solve=load_solution(1761)().minTrioDegree
        self.assertEqual(solve(6,[[1,2],[1,3],[3,2],[4,1],[5,2],[3,6]]),3)
        self.assertEqual(solve(3,[[1,2],[2,3]]),-1)
        self.assertEqual(solve(3,[[1,2],[2,3],[1,3]]),0)
    def test_1763(self):
        solve=load_solution(1763)().longestNiceSubstring
        self.assertEqual(solve('YazaAay'),'aAa')
        self.assertEqual(solve('Bb'),'Bb')
        self.assertEqual(solve('c'),'')
    def test_1764(self):
        solve=load_solution(1764)().canChoose
        self.assertTrue(solve([[1,-1,-1],[3,-2,0]], [1,-1,0,1,-1,-1,3,-2,0]))
        self.assertFalse(solve([[10,-2],[1,2,3,4]], [1,2,3,4,10,-2]))
        self.assertTrue(solve([[1,1,2],[3]], [1,1,1,2,3]))
    def test_1765(self):
        solve=load_solution(1765)().highestPeak
        self.assertEqual(solve([[0,1],[0,0]]),[[1,0],[2,1]])
        self.assertEqual(solve([[0,0,1],[1,0,0],[0,0,0]]),[[1,1,0],[0,1,1],[1,2,2]])
    def test_1766(self):
        solve=load_solution(1766)().getCoprimes
        self.assertEqual(solve([2,3,3,2],[[0,1],[1,2],[1,3]]),[-1,0,0,1])
        self.assertEqual(solve([1]*3000,[[i,i+1] for i in range(2999)]),list(range(-1,2999)))
    def test_1768(self):
        solve=load_solution(1768)().mergeAlternately
        self.assertEqual(solve('abc','pqr'),'apbqcr')
        self.assertEqual(solve('ab','pqrs'),'apbqrs')
    def test_1769(self):
        solve=load_solution(1769)().minOperations
        self.assertEqual(solve('110'),[1,1,3])
        self.assertEqual(solve('001011'),[11,8,5,4,3,4])
    def test_1770(self):
        solve=load_solution(1770)().maximumScore
        self.assertEqual(solve([1,2,3],[3,2,1]),14)
        self.assertEqual(solve([-5,-3,-3,-2,7,1],[-10,-5,3,4,6]),102)
