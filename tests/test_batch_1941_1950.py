import unittest
from tests.helpers import load_solution


class Batch1941To1950Tests(unittest.TestCase):
    def test_1941(self):
        solve=load_solution(1941)().areOccurrencesEqual
        self.assertTrue(solve('abacbc'))
        self.assertFalse(solve('aaabb'))
    def test_1942(self):
        solve=load_solution(1942)().smallestChair
        self.assertEqual(solve([[1,4],[2,3],[4,6]],1),1)
        self.assertEqual(solve([[3,10],[1,5],[2,6]],0),2)
    def test_1943(self):
        solve=load_solution(1943)().splitPainting
        self.assertEqual(solve([[1,4,5],[4,7,7],[1,7,9]]),[[1,4,14],[4,7,16]])
        self.assertEqual(solve([[1,4,5],[1,4,7],[4,7,1],[4,7,11]]),[[1,4,12],[4,7,12]])
    def test_1944(self):
        solve=load_solution(1944)().canSeePersonsCount
        self.assertEqual(solve([10,6,8,5,11,9]),[3,1,2,1,1,0])
        self.assertEqual(solve([5,1,2,3,10]),[4,1,1,1,0])
    def test_1945(self):
        solve=load_solution(1945)().getLucky
        self.assertEqual(solve('iiii',1),36)
        self.assertEqual(solve('leetcode',2),6)
    def test_1946(self):
        solve=load_solution(1946)().maximumNumber
        self.assertEqual(solve('132',[9,8,5,0,3,6,4,2,6,8]),'832')
        self.assertEqual(solve('021',[9,4,3,5,7,2,1,9,0,6]),'934')
    def test_1947(self):
        solve=load_solution(1947)().maxCompatibilitySum
        self.assertEqual(solve([[1,1,0],[1,0,1],[0,0,1]],[[1,0,0],[0,0,1],[1,1,0]]),8)
    def test_1948(self):
        solve=load_solution(1948)().deleteDuplicateFolder
        self.assertEqual(sorted(solve([['a'],['c'],['d'],['a','b'],['c','b'],['d','a']])),[['d'],['d','a']])
        self.assertEqual(sorted(solve([['a'],['a','x'],['b'],['b','y']])),[['a'],['a','x'],['b'],['b','y']])
