from itertools import permutations, product
import unittest
from tests.helpers import TreeNode, load_solution, tree_values


class Batch2411To2420Tests(unittest.TestCase):
    def test_2411(self):
        solve = load_solution(2411)().smallestSubarrays
        self.assertEqual(solve([1,0,2,1,3]), [3,3,2,2,1])
        self.assertEqual(solve([0,0,0]), [1,1,1])

    def test_2412(self):
        solve = load_solution(2412)().minimumMoney
        for transactions in ([[2,1],[5,0],[4,2]], [[3,0],[0,3]], [[5,8],[3,4],[7,2]]):
            worst = 0
            for sequence in permutations(transactions):
                spent = required = 0
                for cost,cashback in sequence:
                    required = max(required, spent+cost)
                    spent += cost-cashback
                worst = max(worst,required)
            self.assertEqual(solve(transactions),worst)

    def test_2413(self):
        solve = load_solution(2413)().smallestEvenMultiple
        self.assertEqual(solve(5),10)
        self.assertEqual(solve(6),6)

    def test_2414(self):
        solve = load_solution(2414)().longestContinuousSubstring
        self.assertEqual(solve('abacaba'),2)
        self.assertEqual(solve('abcde'),5)
        self.assertEqual(solve('za'),1)

    def test_2415(self):
        solve = load_solution(2415)().reverseOddLevels
        root = TreeNode(2,TreeNode(3,TreeNode(8),TreeNode(13)),
                        TreeNode(5,TreeNode(21),TreeNode(34)))
        self.assertEqual(tree_values(solve(root)),
                         (2,(5,(8,None,None),(13,None,None)),(3,(21,None,None),(34,None,None))))

    def test_2416(self):
        solve = load_solution(2416)().sumPrefixScores
        self.assertEqual(solve(['abc','ab','bc','b']), [5,4,3,2])
        for words in product(('a','ab','ba','abc'),repeat=4):
            expected = [sum(other.startswith(word[:i]) for i in range(1,len(word)+1)
                            for other in words) for word in words]
            self.assertEqual(solve(words),expected)

    def test_2418(self):
        solve = load_solution(2418)().sortPeople
        self.assertEqual(solve(['Mary','John','Emma'],[180,165,170]), ['Mary','Emma','John'])

    def test_2419(self):
        solve = load_solution(2419)().longestSubarray
        self.assertEqual(solve([1,2,3,3,2,2]),2)
        self.assertEqual(solve([1,2,3,4]),1)

    def test_2420(self):
        solve = load_solution(2420)().goodIndices
        self.assertEqual(solve([2,1,1,1,3,4,1],2), [2,3])
        self.assertEqual(solve([2,1,1,2],2), [])
        self.assertEqual(solve([3,2,1,2,3],1), [1,2,3])
