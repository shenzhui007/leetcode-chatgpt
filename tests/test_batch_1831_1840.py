import random
import unittest
from tests.helpers import load_solution


class Batch1831To1840Tests(unittest.TestCase):
    def test_1832(self):
        solve=load_solution(1832)().checkIfPangram
        self.assertTrue(solve('thequickbrownfoxjumpsoverthelazydog'))
        self.assertFalse(solve('leetcode'))
    def test_1833(self):
        solve=load_solution(1833)().maxIceCream
        self.assertEqual(solve([1,3,2,4,1],7),4)
        self.assertEqual(solve([10,6,8,7,7,8],5),0)
    def test_1834(self):
        solve=load_solution(1834)().getOrder
        self.assertEqual(solve([[1,2],[2,4],[3,2],[4,1]]),[0,2,3,1])
        self.assertEqual(solve([[7,10],[7,12],[7,5],[7,4],[7,2]]),[4,3,2,0,1])
    def test_1835(self):
        solve=load_solution(1835)().getXORSum
        self.assertEqual(solve([1,2,3],[6,5]),0)
        self.assertEqual(solve([12],[4]),4)
    def test_1837(self):
        solve=load_solution(1837)().sumBase
        self.assertEqual(solve(34,6),9)
        self.assertEqual(solve(10,10),1)
    def test_1838(self):
        solve=load_solution(1838)().maxFrequency
        self.assertEqual(solve([1,2,4],5),3)
        self.assertEqual(solve([1,4,8,13],5),2)
        self.assertEqual(solve([3,9,6],2),1)
    def test_1839(self):
        solve=load_solution(1839)().longestBeautifulSubstring
        self.assertEqual(solve('aeiaaioaaaaeiiiiouuuooaauuaeiu'),13)
        self.assertEqual(solve('aeeeiiiioooauuuaeiou'),5)
        self.assertEqual(solve('a'),0)
    def test_1840(self):
        solve=load_solution(1840)().maxBuilding
        self.assertEqual(solve(5,[[2,1],[4,1]]),2)
        self.assertEqual(solve(6,[]),5)
        self.assertEqual(solve(10,[[5,3],[2,5],[7,4],[10,3]]),5)
        rng=random.Random(1840)
        for _ in range(40):
            n=rng.randrange(2,20)
            caps=[[i,rng.randrange(n)] for i in range(2,n+1) if rng.random()<0.3]
            expected=max(min(h+abs(x-i) for x,h in [[1,0]]+caps) for i in range(1,n+1))
            self.assertEqual(solve(n,caps),expected)
