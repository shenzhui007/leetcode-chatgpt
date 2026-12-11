import itertools
import unittest
from tests.helpers import load_solution


class Batch1731To1740Tests(unittest.TestCase):
    def test_1732(self):
        solve=load_solution(1732)().largestAltitude
        self.assertEqual(solve([-5,1,5,0,-7]),1)
        self.assertEqual(solve([-4,-3,-2,-1,4,3,2]),0)
    def test_1733(self):
        solve=load_solution(1733)().minimumTeachings
        self.assertEqual(solve(2,[[1],[2],[1,2]],[[1,2],[1,3],[2,3]]),1)
        self.assertEqual(solve(3,[[2],[1,3],[1,2],[3]],[[1,4],[1,2],[3,4],[2,3]]),2)
    def test_1734(self):
        solve=load_solution(1734)().decode
        for perm in itertools.permutations(range(1,6)):
            self.assertEqual(solve([a^b for a,b in zip(perm,perm[1:])]),list(perm))
    def test_1735(self):
        solve=load_solution(1735)().waysToFillArray
        self.assertEqual(solve([[2,6],[5,1],[73,660]]),[4,1,50734910])
        self.assertEqual(solve([[1,1],[1,10000],[3,8]]),[1,1,10])
    def test_1736(self):
        solve=load_solution(1736)().maximumTime
        self.assertEqual(solve('2?:?0'),'23:50')
        self.assertEqual(solve('?4:0?'),'14:09')
        self.assertEqual(solve('??:??'),'23:59')
    def test_1737(self):
        solve=load_solution(1737)().minCharacters
        self.assertEqual(solve('aba','caa'),2)
        self.assertEqual(solve('dabadd','cda'),3)
    def test_1738(self):
        solve=load_solution(1738)().kthLargestValue
        self.assertEqual([solve([[5,2],[1,6]],k) for k in range(1,5)],[7,5,4,0])
    def test_1739(self):
        solve=load_solution(1739)().minimumBoxes
        self.assertEqual([solve(n) for n in range(1,11)],[1,2,3,3,4,5,5,6,6,6])
        self.assertEqual(solve(10**9),1650467)
