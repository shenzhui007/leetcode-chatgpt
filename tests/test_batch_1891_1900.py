import unittest
from tests.helpers import load_solution


class Batch1891To1900Tests(unittest.TestCase):
    def test_1893(self):
        solve=load_solution(1893)().isCovered
        self.assertTrue(solve([[1,2],[3,4],[5,6]],2,5))
        self.assertFalse(solve([[1,10],[10,20]],21,21))
    def test_1894(self):
        solve=load_solution(1894)().chalkReplacer
        self.assertEqual(solve([5,1,5],22),0)
        self.assertEqual(solve([3,4,1,2],25),1)
    def test_1895(self):
        solve=load_solution(1895)().largestMagicSquare
        self.assertEqual(solve([[7,1,4,5,6],[2,5,1,6,4],[1,5,4,3,2],[1,2,7,3,4]]),3)
        self.assertEqual(solve([[5,1,3,1],[9,3,3,1],[1,3,3,8]]),2)
    def test_1896(self):
        solve=load_solution(1896)().minOperationsToFlip
        self.assertEqual(solve('1&(0|1)'),1)
        self.assertEqual(solve('(0&0)&(0&0&0)'),3)
        self.assertEqual(solve('(0|(1|0&1))'),1)
    def test_1897(self):
        solve=load_solution(1897)().makeEqual
        self.assertTrue(solve(['abc','aabc','bc']))
        self.assertFalse(solve(['ab','a']))
