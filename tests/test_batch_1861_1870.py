import itertools
import unittest
from tests.helpers import load_solution


class Batch1861To1870Tests(unittest.TestCase):
    def test_1861(self):
        solve=load_solution(1861)().rotateTheBox
        self.assertEqual(solve([list('#.#')]),[list('.'),list('#'),list('#')])
        self.assertEqual(solve([list('#.*.'),list('##*.')]),[list('#.'),list('##'),list('**'),list('..')])
    def test_1862(self):
        solve=load_solution(1862)().sumOfFlooredPairs
        self.assertEqual(solve([2,5,9]),10)
        self.assertEqual(solve([7]*7),49)
    def test_1863(self):
        solve=load_solution(1863)().subsetXORSum
        self.assertEqual(solve([1,3]),6)
        self.assertEqual(solve([5,1,6]),28)
    def test_1864(self):
        solve=load_solution(1864)().minSwaps
        self.assertEqual(solve('111000'),1)
        self.assertEqual(solve('010'),0)
        self.assertEqual(solve('1110'),-1)
    def test_1865(self):
        pair=load_solution(1865,'FindSumPairs')([1,1,2,2,2,3],[1,4,5,2,5,4])
        self.assertEqual(pair.count(7),8)
        pair.add(3,2)
        self.assertEqual(pair.count(8),2)
        self.assertEqual(pair.count(4),1)
    def test_1866(self):
        solve=load_solution(1866)().rearrangeSticks
        self.assertEqual(solve(3,2),3)
        self.assertEqual(solve(5,5),1)
        for n in range(1,7):
            expected=[0]*(n+1)
            for perm in itertools.permutations(range(1,n+1)):
                count=0
                largest=0
                for x in perm:
                    if x>largest:
                        count+=1
                        largest=x
                expected[count]+=1
            self.assertEqual([solve(n,k) for k in range(1,n+1)],expected[1:])
    def test_1869(self):
        solve=load_solution(1869)().checkZeroOnes
        self.assertTrue(solve('1101'))
        self.assertFalse(solve('111000'))
        self.assertFalse(solve('110100010'))
    def test_1870(self):
        solve=load_solution(1870)().minSpeedOnTime
        self.assertEqual(solve([1,3,2],6),1)
        self.assertEqual(solve([1,3,2],2.7),3)
        self.assertEqual(solve([1,3,2],1.9),-1)
        self.assertEqual(solve([100000],0.01),10000000)
