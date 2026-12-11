import unittest
from tests.helpers import load_solution, linked_list, list_values


class Batch1721To1730Tests(unittest.TestCase):
    def test_1721(self):
        solve=load_solution(1721)().swapNodes
        self.assertEqual(list_values(solve(linked_list([1,2,3,4,5]),2)),[1,4,3,2,5])
        self.assertEqual(list_values(solve(linked_list([1]),1)),[1])
    def test_1722(self):
        solve=load_solution(1722)().minimumHammingDistance
        self.assertEqual(solve([1,2,3,4],[2,1,4,5],[[0,1],[2,3]]),1)
        self.assertEqual(solve([5,1,2,4,3],[1,5,4,2,3],[[0,4],[4,2],[1,3],[1,4]]),0)
    def test_1723(self):
        solve=load_solution(1723)().minimumTimeRequired
        self.assertEqual(solve([3,2,3],3),3)
        self.assertEqual(solve([1,2,4,7,8],2),11)
        self.assertEqual(solve([12,9,10,6,8,7],3),18)
    def test_1725(self):
        solve=load_solution(1725)().countGoodRectangles
        self.assertEqual(solve([[5,8],[3,9],[5,12],[16,5]]),3)
        self.assertEqual(solve([[2,3],[3,7],[4,3],[3,7]]),3)
    def test_1726(self):
        solve=load_solution(1726)().tupleSameProduct
        self.assertEqual(solve([2,3,4,6]),8)
        self.assertEqual(solve([1,2,4,5,10]),16)
    def test_1727(self):
        solve=load_solution(1727)().largestSubmatrix
        self.assertEqual(solve([[0,0,1],[1,1,1],[1,0,1]]),4)
        self.assertEqual(solve([[1,0,1,0,1]]),3)
    def test_1728(self):
        solve=load_solution(1728)().canMouseWin
        self.assertTrue(solve(["####F","#C...","M...."],1,2))
        self.assertTrue(solve(["M.C...F"],1,4))
        self.assertFalse(solve(["M.C...F"],1,3))
        self.assertFalse(solve(["C#F","###","M.."],1,1))
        self.assertTrue(solve(["MF#C"],1,1))
