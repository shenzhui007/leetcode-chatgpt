import itertools
import unittest
from tests.helpers import load_solution


class Batch2031To2040Tests(unittest.TestCase):
    def test_2032(self):
        solve=load_solution(2032)().twoOutOfThree
        self.assertEqual(set(solve([1,1,3,2],[2,3],[3])),{2,3})
        self.assertEqual(set(solve([1],[2],[3])),set())
    def test_2033(self):
        solve=load_solution(2033)().minOperations
        self.assertEqual(solve([[2,4],[6,8]],2),4)
        self.assertEqual(solve([[1,5],[2,3]],1),5)
        self.assertEqual(solve([[1,2],[3,4]],2),-1)
    def test_2034(self):
        stock=load_solution(2034,'StockPrice')()
        stock.update(1,10);stock.update(2,5)
        self.assertEqual(stock.current(),5)
        self.assertEqual(stock.maximum(),10)
        stock.update(1,3)
        self.assertEqual(stock.maximum(),5)
        stock.update(4,2)
        self.assertEqual(stock.minimum(),2)
        stock.update(4,9)
        self.assertEqual(stock.current(),9)
        self.assertEqual(stock.minimum(),3)
    def test_2035(self):
        solve=load_solution(2035)().minimumDifference
        self.assertEqual(solve([3,9,7,3]),2)
        self.assertEqual(solve([-36,36]),72)
        self.assertEqual(solve([2,-1,0,4,-2,-9]),0)
        for nums in itertools.product(range(-2,3),repeat=4):
            expected=min(abs(sum(nums)-2*sum(x)) for x in itertools.combinations(nums,2))
            self.assertEqual(solve(nums),expected)
    def test_2037(self):
        solve=load_solution(2037)().minMovesToSeat
        self.assertEqual(solve([3,1,5],[2,7,4]),4)
        self.assertEqual(solve([2,2,6,6],[1,3,2,6]),4)
    def test_2038(self):
        solve=load_solution(2038)().winnerOfGame
        self.assertTrue(solve('AAABABB'))
        self.assertFalse(solve('AA'))
        self.assertFalse(solve('ABBBBBBBAAA'))
    def test_2039(self):
        solve=load_solution(2039)().networkBecomesIdle
        self.assertEqual(solve([[0,1],[1,2]],[0,2,1]),8)
        self.assertEqual(solve([[0,1],[0,2],[1,2]],[0,10,10]),3)
    def test_2040(self):
        solve=load_solution(2040)().kthSmallestProduct
        self.assertEqual(solve([2,5],[3,4],2),8)
        self.assertEqual(solve([-4,-2,0,3],[2,4],6),0)
        values=list(itertools.combinations_with_replacement(range(-2,3),3))
        for a in values:
            for b in values:
                products=sorted(x*y for x in a for y in b)
                for k,p in enumerate(products,1):
                    self.assertEqual(solve(a,b,k),p)
