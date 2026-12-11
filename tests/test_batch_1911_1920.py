import itertools
import unittest
from tests.helpers import load_solution


class Batch1911To1920Tests(unittest.TestCase):
    def test_1911(self):
        solve=load_solution(1911)().maxAlternatingSum
        self.assertEqual(solve([4,2,5,3]),7)
        self.assertEqual(solve([6,2,1,2,4,5]),10)
    def test_1912(self):
        cls=load_solution(1912,'MovieRentingSystem')
        manager=cls(3,[[0,1,5],[0,2,6],[0,3,7],[1,1,4],[1,2,7],[2,1,5]])
        self.assertEqual(manager.search(1),[1,0,2])
        manager.rent(0,1); manager.rent(1,2)
        self.assertEqual(manager.report(),[[0,1],[1,2]])
        manager.drop(1,2)
        self.assertEqual(manager.search(2),[0,1])
        for _ in range(10):
            manager.rent(0,2)
            self.assertEqual(manager.search(2),[1])
            manager.drop(0,2)
            self.assertEqual(manager.search(2),[0,1])
        self.assertEqual(manager.report(),[[0,1]])
    def test_1913(self):
        solve=load_solution(1913)().maxProductDifference
        self.assertEqual(solve([5,6,2,7,4]),34)
    def test_1914(self):
        solve=load_solution(1914)().rotateGrid
        self.assertEqual(solve([[40,10],[30,20]],1),[[10,20],[40,30]])
        self.assertEqual(solve([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]],2),[[3,4,8,12],[2,11,10,16],[1,7,6,15],[5,9,13,14]])
    def test_1915(self):
        solve=load_solution(1915)().wonderfulSubstrings
        self.assertEqual(solve('aba'),4)
        self.assertEqual(solve('aabb'),9)
    def test_1916(self):
        solve=load_solution(1916)().waysToBuildRooms
        for parents in [[-1,0,1],[-1,0,0,1,2],[-1,3,0,0,2]]:
            expected=0
            for perm in itertools.permutations(range(1,len(parents))):
                position={x:i for i,x in enumerate((0,)+perm)}
                expected+=all(position[parents[x]]<position[x] for x in perm)
            self.assertEqual(solve(parents),expected)
    def test_1920(self):
        solve=load_solution(1920)().buildArray
        self.assertEqual(solve([0,2,1,5,3,4]),[0,1,2,4,5,3])
