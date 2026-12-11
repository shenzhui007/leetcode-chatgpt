import unittest
from tests.helpers import load_solution


class Batch2341To2350Tests(unittest.TestCase):
    def test_2341(self):
        solve = load_solution(2341)().numberOfPairs
        self.assertEqual(solve([1,3,2,1,3,2,2]), [3,1])
        self.assertEqual(solve([0]), [0,1])

    def test_2342(self):
        solve = load_solution(2342)().maximumSum
        self.assertEqual(solve([18,43,36,13,7]), 54)
        self.assertEqual(solve([10,12,19,14]), -1)

    def test_2343(self):
        solve = load_solution(2343)().smallestTrimmedNumbers
        self.assertEqual(solve(['102','473','251','814'],[[1,1],[2,3],[4,2],[1,2]]), [2,2,1,0])
        self.assertEqual(solve(['24','37','96','04'],[[2,1],[2,2]]), [3,0])
        nums = ['000','011','021','010','010','100']
        queries = [[k, trim] for k in range(1,7) for trim in (3,1,2)]
        expected = [sorted(range(len(nums)),key=lambda i: nums[i][-t:])[k-1] for k,t in queries]
        self.assertEqual(solve(nums,queries), expected)

    def test_2344(self):
        solve = load_solution(2344)().minOperations
        self.assertEqual(solve([2,3,2,4,3],[9,6,9,3,15]), 2)
        self.assertEqual(solve([4,3,6],[8,2,6,10]), -1)

    def test_2347(self):
        solve = load_solution(2347)().bestHand
        self.assertEqual(solve([13,2,3,1,9],list('aaaaa')), 'Flush')
        self.assertEqual(solve([4,4,2,4,4],list('daabc')), 'Three of a Kind')
        self.assertEqual(solve([10,10,2,12,9],list('abcaa')), 'Pair')

    def test_2348(self):
        solve = load_solution(2348)().zeroFilledSubarray
        self.assertEqual(solve([1,3,0,0,2,0,0,4]), 6)
        self.assertEqual(solve([0,0,0,2,0,0]), 9)
        self.assertEqual(solve([2,10,2019]), 0)

    def test_2349(self):
        containers = load_solution(2349,'NumberContainers')()
        self.assertEqual(containers.find(10), -1)
        containers.change(2,10); containers.change(1,10)
        self.assertEqual(containers.find(10), 1)
        containers.change(1,20)
        self.assertEqual(containers.find(10), 2)
        containers.change(2,20)
        self.assertEqual(containers.find(10), -1)

    def test_2350(self):
        solve = load_solution(2350)().shortestSequence
        self.assertEqual(solve([1,1,2,2],2), 2)
        self.assertEqual(solve([1,2,1,2],2), 3)
        self.assertEqual(solve([1,2],4), 1)
