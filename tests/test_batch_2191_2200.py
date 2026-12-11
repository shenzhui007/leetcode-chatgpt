from collections import deque
import unittest
from tests.helpers import load_solution, tree_values


class Batch2191To2200Tests(unittest.TestCase):
    def test_2191(self):
        solve = load_solution(2191)().sortJumbled
        self.assertEqual(solve([8,9,4,0,2,1,3,5,7,6],[991,338,38]), [338,38,991])
        self.assertEqual(solve(list(range(10)),[789,456,123,0]), [0,123,456,789])

    def test_2192(self):
        solve = load_solution(2192)().getAncestors
        self.assertEqual(solve(5,[[0,1],[0,2],[1,3],[2,3],[3,4]]),
                         [[],[0],[0],[0,1,2],[0,1,2,3]])
        self.assertEqual(solve(3,[[2,0],[2,1],[1,0]]), [[1,2],[2],[]])

    def test_2193(self):
        solve = load_solution(2193)().minMovesToMakePalindrome
        self.assertEqual(solve('aabb'), 2)
        self.assertEqual(solve('letelt'), 2)
        for sample in ('abbcc','aabcc','bcbca','abba','cccaa','abb'):
            queue = deque([(sample, 0)])
            seen = {sample}
            while queue:
                word, distance = queue.popleft()
                if word == word[::-1]:
                    break
                for i in range(len(word)-1):
                    nxt = word[:i]+word[i+1]+word[i]+word[i+2:]
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt,distance+1))
            self.assertEqual(solve(sample), distance)

    def test_2194(self):
        solve = load_solution(2194)().cellsInRange
        self.assertEqual(solve('K1:L2'), ['K1','K2','L1','L2'])
        self.assertEqual(solve('A9:C9'), ['A9','B9','C9'])

    def test_2195(self):
        solve = load_solution(2195)().minimalKSum
        self.assertEqual(solve([1,4,25,10,25],2), 5)
        self.assertEqual(solve([5,6],6), 25)
        self.assertEqual(solve([1,2,2],1), 3)

    def test_2196(self):
        solve = load_solution(2196)().createBinaryTree
        root = solve([[20,15,1],[20,17,0],[50,20,1],[50,80,0],[80,19,1]])
        self.assertEqual(tree_values(root),
                         (50,(20,(15,None,None),(17,None,None)),(80,(19,None,None),None)))

    def test_2197(self):
        solve = load_solution(2197)().replaceNonCoprimes
        self.assertEqual(solve([6,4,3,2,7,6,2]), [12,7,6])
        self.assertEqual(solve([2,2,1,1,3,3,3]), [2,1,1,3])

    def test_2200(self):
        solve = load_solution(2200)().findKDistantIndices
        self.assertEqual(solve([3,4,9,1,3,9,5],9,1), [1,2,3,4,5,6])
        self.assertEqual(solve([2,2,2,2,2],2,2), [0,1,2,3,4])
