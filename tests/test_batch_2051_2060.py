import unittest
from tests.helpers import load_solution


class Batch2051To2060Tests(unittest.TestCase):
    def test_2053(self):
        solve=load_solution(2053)().kthDistinct
        self.assertEqual(solve(['d','b','c','b','c','a'],2),'a')
        self.assertEqual(solve(['a','b','a'],2),'')
    def test_2054(self):
        solve=load_solution(2054)().maxTwoEvents
        self.assertEqual(solve([[1,3,2],[4,5,2],[2,4,3]]),4)
        self.assertEqual(solve([[1,3,2],[4,5,2],[1,5,5]]),5)
        self.assertEqual(solve([[1,2,3],[2,3,4]]),4)
    def test_2055(self):
        solve=load_solution(2055)().platesBetweenCandles
        self.assertEqual(solve('**|**|***|',[[2,5],[5,9],[0,1],[0,9]]),[2,3,0,5])
        self.assertEqual(solve('****',[[0,3]]),[0])
    def test_2056(self):
        solve=load_solution(2056)().countCombinations
        self.assertEqual(solve(['rook'],[[1,1]]),15)
        self.assertEqual(solve(['queen'],[[1,1]]),22)
        self.assertEqual(solve(['bishop'],[[4,3]]),12)
        self.assertEqual(solve(['rook','rook'],[[1,1],[8,8]]),223)
    def test_2057(self):
        solve=load_solution(2057)().smallestEqual
        self.assertEqual(solve([0,1,2]),0)
        self.assertEqual(solve([4,3,2,1]),2)
        self.assertEqual(solve([1,2,3,4,5,6,7,8,9,0]),-1)
    def test_2058(self):
        solve=load_solution(2058)().nodesBetweenCriticalPoints
        class Node:
            def __init__(self,val,nxt):
                self.val,self.next=val,nxt
        def linked(values):
            head=None
            for x in reversed(values):
                head=Node(x,head)
            return head
        self.assertEqual(solve(linked([3,1])),[-1,-1])
        self.assertEqual(solve(linked([5,3,1,2,5,1,2])),[1,3])
        self.assertEqual(solve(linked([2,3,3,2])),[-1,-1])
    def test_2059(self):
        solve=load_solution(2059)().minimumOperations
        self.assertEqual(solve([2,4,12],2,12),2)
        self.assertEqual(solve([3,5,7],0,-4),2)
        self.assertEqual(solve([2,8,16],0,1),-1)
    def test_2060(self):
        solve=load_solution(2060)().possiblyEquals
        self.assertTrue(solve('internationalization','i18n'))
        self.assertTrue(solve('l123e','44'))
        self.assertFalse(solve('a5b','c5b'))
        self.assertTrue(solve('2a2','3a1'))
        self.assertTrue(solve('112s','g841'))
        self.assertFalse(solve('112s','g842'))
        self.assertTrue(solve('999','999'))
