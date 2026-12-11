import unittest
from tests.helpers import load_solution


class Batch1781To1790Tests(unittest.TestCase):
    def test_1781(self):
        solve=load_solution(1781)().beautySum
        self.assertEqual(solve('aabcb'),5)
        self.assertEqual(solve('aabcbaa'),17)
        self.assertEqual(solve('aaaa'),0)
    def test_1782(self):
        solve=load_solution(1782)().countPairs
        self.assertEqual(solve(4,[[1,2],[2,4],[1,3],[2,3],[2,1]],[2,3]),[6,5])
        edges=[[1,2],[1,2],[2,3],[3,4],[1,4],[1,3]]
        queries=list(range(8))
        self.assertEqual(solve(4,edges,queries),[sum(sum(u in e or v in e for e in edges)>q for u in range(1,5) for v in range(u+1,5)) for q in queries])
    def test_1784(self):
        solve=load_solution(1784)().checkOnesSegment
        self.assertFalse(solve('1001'))
        self.assertTrue(solve('110'))
        self.assertTrue(solve('1'))
    def test_1785(self):
        solve=load_solution(1785)().minElements
        self.assertEqual(solve([1,-1,1],3,-4),2)
        self.assertEqual(solve([1,-10,9,1],100,0),1)
    def test_1786(self):
        solve=load_solution(1786)().countRestrictedPaths
        self.assertEqual(solve(5,[[1,2,3],[1,3,3],[2,3,1],[1,4,2],[5,2,2],[3,5,1],[5,4,10]]),3)
        self.assertEqual(solve(3,[[1,2,2],[2,3,2],[1,3,5]]),2)
    def test_1787(self):
        solve=load_solution(1787)().minChanges
        self.assertEqual(solve([1,2,0,3,0],1),3)
        self.assertEqual(solve([3,4,5,2,1,7,3,4,7],3),3)
        self.assertEqual(solve([1,2,3,1,2,3],3),0)
    def test_1790(self):
        solve=load_solution(1790)().areAlmostEqual
        self.assertTrue(solve('bank','kanb'))
        self.assertTrue(solve('kelb','kelb'))
        self.assertFalse(solve('attack','defend'))
        self.assertFalse(solve('aa','ab'))
