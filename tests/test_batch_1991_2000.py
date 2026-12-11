import itertools
import unittest
from math import prod
from tests.helpers import load_solution


class Batch1991To2000Tests(unittest.TestCase):
    def test_1991(self):
        solve=load_solution(1991)().findMiddleIndex
        self.assertEqual(solve([2,3,-1,8,4]),3)
        self.assertEqual(solve([1,-1,4]),2)
        self.assertEqual(solve([2,5]),-1)
    def test_1992(self):
        solve=load_solution(1992)().findFarmland
        self.assertEqual(solve([[1,0,0],[0,1,1],[0,1,1]]),[[0,0,0,0],[1,1,2,2]])
        self.assertEqual(solve([[1,1],[1,1]]),[[0,0,1,1]])
        self.assertEqual(solve([[0]]),[])
    def test_1993(self):
        tree=load_solution(1993,'LockingTree')([-1,0,0,1,1,2,2])
        self.assertTrue(tree.lock(2,2))
        self.assertFalse(tree.unlock(2,3))
        self.assertTrue(tree.unlock(2,2))
        self.assertTrue(tree.lock(4,5))
        self.assertTrue(tree.upgrade(0,1))
        self.assertFalse(tree.lock(0,1))
        self.assertFalse(tree.upgrade(1,1))
        self.assertTrue(tree.lock(4,1))
    def test_1994(self):
        solve=load_solution(1994)().numberOfGoodSubsets
        self.assertEqual(solve([1,2,3,4]),6)
        self.assertEqual(solve([4,2,3,15]),5)
        for nums in itertools.product([1,2,3,4,6],repeat=4):
            expected=0
            for mask in range(1,1<<len(nums)):
                p=prod(nums[i] for i in range(len(nums)) if mask>>i&1)
                expected+=p>1 and p%4!=0 and p%9!=0
            self.assertEqual(solve(nums),expected)
    def test_1995(self):
        solve=load_solution(1995)().countQuadruplets
        self.assertEqual(solve([1,2,3,6]),1)
        self.assertEqual(solve([1,1,1,3,5]),4)
        for nums in itertools.product(range(1,4),repeat=6):
            expected=sum(a+b+c==d for a,b,c,d in itertools.combinations(nums,4))
            self.assertEqual(solve(nums),expected)
    def test_1996(self):
        solve=load_solution(1996)().numberOfWeakCharacters
        self.assertEqual(solve([[5,5],[6,3],[3,6]]),0)
        self.assertEqual(solve([[2,2],[3,3]]),1)
        self.assertEqual(solve([[1,5],[10,4],[4,3]]),1)
        self.assertEqual(solve([[2,5],[2,8],[2,1]]),0)
    def test_1997(self):
        solve=load_solution(1997)().firstDayBeenInAllRooms
        self.assertEqual(solve([0,0]),2)
        self.assertEqual(solve([0,0,2]),6)
        self.assertEqual(solve([0,1,2,0]),6)
    def test_1998(self):
        solve=load_solution(1998)().gcdSort
        self.assertTrue(solve([7,21,3]))
        self.assertFalse(solve([5,2,6,2]))
        self.assertTrue(solve([10,5,9,3,15]))
    def test_2000(self):
        solve=load_solution(2000)().reversePrefix
        self.assertEqual(solve('abcdefd','d'),'dcbaefd')
        self.assertEqual(solve('xyxzxe','z'),'zxyxxe')
        self.assertEqual(solve('abcd','z'),'abcd')
