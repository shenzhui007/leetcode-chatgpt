import unittest
from tests.helpers import load_solution


class Batch1791To1800Tests(unittest.TestCase):
    def test_1791(self):
        solve=load_solution(1791)().findCenter
        self.assertEqual(solve([[1,2],[2,3],[4,2]]),2)
        self.assertEqual(solve([[1,2],[5,1],[1,3],[1,4]]),1)
    def test_1792(self):
        solve=load_solution(1792)().maxAverageRatio
        self.assertAlmostEqual(solve([[1,2],[3,5],[2,2]],2),0.783333333333)
        self.assertAlmostEqual(solve([[2,4],[3,9],[4,5],[2,10]],4),0.534848484848)
    def test_1793(self):
        solve=load_solution(1793)().maximumScore
        self.assertEqual(solve([1,4,3,7,4,5],3),15)
        self.assertEqual(solve([5,5,4,5,4,1,1,1],0),20)
        self.assertEqual(solve([1],0),1)
    def test_1796(self):
        solve=load_solution(1796)().secondHighest
        self.assertEqual(solve('dfa12321afd'),2)
        self.assertEqual(solve('abc1111'),-1)
        self.assertEqual(solve('90'),0)
    def test_1797(self):
        manager=load_solution(1797,'AuthenticationManager')(5)
        manager.renew('aaa',1)
        manager.generate('aaa',2)
        self.assertEqual(manager.countUnexpiredTokens(6),1)
        manager.generate('bbb',7)
        manager.renew('aaa',8)
        manager.renew('bbb',10)
        self.assertEqual(manager.countUnexpiredTokens(15),0)
    def test_1798(self):
        solve=load_solution(1798)().getMaximumConsecutive
        self.assertEqual(solve([1,3]),2)
        self.assertEqual(solve([1,1,1,4]),8)
        self.assertEqual(solve([1,4,10,3,1]),20)
    def test_1799(self):
        solve=load_solution(1799)().maxScore
        self.assertEqual(solve([1,2]),1)
        self.assertEqual(solve([3,4,6,8]),11)
        self.assertEqual(solve([1,2,3,4,5,6]),14)
    def test_1800(self):
        solve=load_solution(1800)().maxAscendingSum
        self.assertEqual(solve([10,20,30,5,10,50]),65)
        self.assertEqual(solve([10,20,30,40,50]),150)
        self.assertEqual(solve([100,50]),100)
