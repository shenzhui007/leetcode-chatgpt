import unittest
from tests.helpers import load_solution


class Batch2011To2020Tests(unittest.TestCase):
    def test_2011(self):
        solve=load_solution(2011)().finalValueAfterOperations
        self.assertEqual(solve(['--X','X++','X++']),1)
        self.assertEqual(solve(['X++','++X','--X','X--']),0)
    def test_2012(self):
        solve=load_solution(2012)().sumOfBeauties
        self.assertEqual(solve([1,2,3]),2)
        self.assertEqual(solve([2,4,6,4]),1)
        self.assertEqual(solve([3,2,1]),0)
    def test_2013(self):
        squares=load_solution(2013,'DetectSquares')()
        for point in [[3,10],[11,2],[3,2]]:
            squares.add(point)
        self.assertEqual(squares.count([11,10]),1)
        self.assertEqual(squares.count([14,8]),0)
        squares.add([11,2])
        self.assertEqual(squares.count([11,10]),2)
    def test_2014(self):
        solve=load_solution(2014)().longestSubsequenceRepeatedK
        self.assertEqual(solve('letsleetcode',2),'let')
        self.assertEqual(solve('bb',2),'b')
        self.assertEqual(solve('ab',2),'')
        self.assertEqual(solve('aaaaaa',2),'aaa')
    def test_2016(self):
        solve=load_solution(2016)().maximumDifference
        self.assertEqual(solve([7,1,5,4]),4)
        self.assertEqual(solve([9,4,3,2]),-1)
        self.assertEqual(solve([1,5,2,10]),9)
    def test_2017(self):
        solve=load_solution(2017)().gridGame
        self.assertEqual(solve([[2,5,4],[1,5,1]]),4)
        self.assertEqual(solve([[3,3,1],[8,5,2]]),4)
        self.assertEqual(solve([[1],[9]]),0)
    def test_2018(self):
        solve=load_solution(2018)().placeWordInCrossword
        self.assertTrue(solve([['#',' ','#'],[' ',' ','#'],['#','c',' ']],'abc'))
        self.assertFalse(solve([[' ','#','a'],[' ','#','c'],[' ','#','a']],'ac'))
        self.assertTrue(solve([['#',' ','#'],[' ',' ','#'],['#',' ','c']],'ca'))
    def test_2019(self):
        solve=load_solution(2019)().scoreOfStudents
        self.assertEqual(solve('7+3*1*2',[20,13,42]),7)
        self.assertEqual(solve('3+5*2',[13,0,10,13,13,16,16]),19)
        self.assertEqual(solve('6+0*1',[12,9,6,4,8,6]),10)
        self.assertEqual(solve('9*9*9*9*0+1',[0,1]),5)
