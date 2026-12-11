from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2181To2190Tests(unittest.TestCase):
    def test_2181(self):
        solve = load_solution(2181)().mergeNodes
        class Node:
            def __init__(self, value, following):
                self.val, self.next = value, following

        head = None
        for value in reversed([0,3,1,0,4,5,2,0]):
            head = Node(value, head)
        merged = solve(head)
        self.assertEqual(merged.val, 4)
        self.assertEqual(merged.next.val, 11)
        self.assertIsNone(merged.next.next)

    def test_2182(self):
        solve = load_solution(2182)().repeatLimitedString
        self.assertEqual(solve('cczazcc',3), 'zzcccac')
        self.assertEqual(solve('aababab',2), 'bbabaa')
        self.assertEqual(solve('aaaaa',1), 'a')

    def test_2183(self):
        solve = load_solution(2183)().countPairs
        for values in product(range(1,5), repeat=4):
            for factor in range(1,10):
                expected = sum(a*b % factor == 0 for i,a in enumerate(values) for b in values[i+1:])
                self.assertEqual(solve(values,factor), expected)

    def test_2185(self):
        solve = load_solution(2185)().prefixCount
        self.assertEqual(solve(['pay','attention','practice','attend'],'at'), 2)
        self.assertEqual(solve(['leetcode','win','loops','success'],'code'), 0)

    def test_2186(self):
        solve = load_solution(2186)().minSteps
        self.assertEqual(solve('leetcode','coats'), 7)
        self.assertEqual(solve('night','thing'), 0)

    def test_2187(self):
        solve = load_solution(2187)().minimumTime
        self.assertEqual(solve([1,2,3],5), 3)
        self.assertEqual(solve([2],1), 2)

    def test_2188(self):
        solve = load_solution(2188)().minimumFinishTime
        self.assertEqual(solve([[2,3],[3,4]],5,4), 21)
        self.assertEqual(solve([[1,10],[2,2],[3,4]],6,5), 25)
        self.assertEqual(solve([[1,10]],8,1), 1)

    def test_2190(self):
        solve = load_solution(2190)().mostFrequent
        self.assertEqual(solve([1,100,200,1,100],1), 100)
        self.assertEqual(solve([2,2,2,2,3],2), 2)
