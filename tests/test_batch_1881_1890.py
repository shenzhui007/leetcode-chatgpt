import itertools
import unittest
from tests.helpers import load_solution


class Batch1881To1890Tests(unittest.TestCase):
    def test_1881(self):
        solve=load_solution(1881)().maxValue
        self.assertEqual(solve('99',9),'999')
        self.assertEqual(solve('-13',2),'-123')
        self.assertEqual(solve('123',5),'5123')
    def test_1882(self):
        solve=load_solution(1882)().assignTasks
        self.assertEqual(solve([3,3,2],[1,2,3,2,1,2]),[2,2,0,2,1,2])
        self.assertEqual(solve([5,1,4,3,2],[2,1,2,4,5,2,1]),[1,4,1,4,1,3,2])
    def test_1883(self):
        solve=load_solution(1883)().minSkips
        self.assertEqual(solve([1,3,2],4,2),1)
        self.assertEqual(solve([7,3,5,5],2,10),2)
        self.assertEqual(solve([7,3,5,5],1,10),-1)
    def test_1884(self):
        solve=load_solution(1884)().twoEggDrop
        self.assertEqual(solve(2),2)
        self.assertEqual(solve(100),14)
    def test_1886(self):
        solve=load_solution(1886)().findRotation
        self.assertTrue(solve([[0,1],[1,0]],[[1,0],[0,1]]))
        self.assertFalse(solve([[0,1],[1,1]],[[1,0],[0,1]]))
    def test_1887(self):
        solve=load_solution(1887)().reductionOperations
        self.assertEqual(solve([5,1,3]),3)
        self.assertEqual(solve([1,1,2,2,3]),4)
    def test_1888(self):
        solve=load_solution(1888)().minFlips
        self.assertEqual(solve('111000'),2)
        self.assertEqual(solve('010'),0)
        for chars in itertools.product('01', repeat=7):
            s=''.join(chars)
            a=[s[i:]+s[:i] for i in range(len(s))]
            self.assertEqual(solve(s),min(sum(int(c)!=(j+start)%2 for j,c in enumerate(t)) for t in a for start in (0,1)))
    def test_1889(self):
        solve=load_solution(1889)().minWastedSpace
        self.assertEqual(solve([2,3,5],[[4,8],[2,8]]),6)
        self.assertEqual(solve([2,3,5],[[1,4],[2,3],[3,4]]),-1)
        self.assertEqual(solve([3,5,8,10,11,12],[[12],[11,9],[10,5,14]]),9)
