import itertools
import unittest
from tests.helpers import load_solution


class Batch1711To1720Tests(unittest.TestCase):
    def test_1711(self):
        solve = load_solution(1711)().countPairs
        self.assertEqual(solve([1,3,5,7,9]), 4)
        self.assertEqual(solve([1,1,1,3,3,3,7]), 15)
        self.assertEqual(solve([0,0,0]), 0)
    def test_1712(self):
        solve = load_solution(1712)().waysToSplit
        for n in range(3,7):
            for a in itertools.product(range(3), repeat=n):
                expected = sum(sum(a[:i]) <= sum(a[i:j]) <= sum(a[j:])
                               for i in range(1,n-1) for j in range(i+1,n))
                self.assertEqual(solve(list(a)), expected, a)
    def test_1713(self):
        solve = load_solution(1713)().minOperations
        self.assertEqual(solve([5,1,3],[9,4,2,3,4]),2)
        self.assertEqual(solve([6,4,8,1,3,2],[4,7,6,2,3,8,6,1]),3)
    def test_1716(self):
        solve = load_solution(1716)().totalMoney
        self.assertEqual([solve(n) for n in [4,10,20]],[10,37,96])
    def test_1717(self):
        solve = load_solution(1717)().maximumGain
        self.assertEqual(solve('cdbcbbaaabab',4,5),19)
        self.assertEqual(solve('aabbaaxybbaabb',5,4),20)
    def test_1718(self):
        solve = load_solution(1718)().constructDistancedSequence
        self.assertEqual(solve(3),[3,1,2,3,2])
        self.assertEqual(solve(5),[5,3,1,4,3,5,2,4,2])
        for n in range(1,12):
            arr = solve(n)
            self.assertEqual(arr.count(1),1)
            for value in range(2,n+1):
                a,b = [i for i,x in enumerate(arr) if x==value]
                self.assertEqual(b-a,value)
    def test_1719(self):
        solve = load_solution(1719)().checkWays
        self.assertEqual(solve([[1,2],[2,3]]),1)
        self.assertEqual(solve([[1,2],[2,3],[1,3]]),2)
        self.assertEqual(solve([[1,2],[2,3],[2,4],[1,5]]),0)
    def test_1720(self):
        solve = load_solution(1720)().decode
        self.assertEqual(solve([1,2,3],1),[1,0,2,1])
        self.assertEqual(solve([6,2,7,3],4),[4,2,0,7,4])
