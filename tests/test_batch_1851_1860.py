import random
import unittest
from tests.helpers import load_solution


class Batch1851To1860Tests(unittest.TestCase):
    def test_1851(self):
        solve=load_solution(1851)().minInterval
        self.assertEqual(solve([[1,4],[2,4],[3,6],[4,4]],[2,3,4,5]),[3,3,1,4])
        self.assertEqual(solve([[2,3],[2,5],[1,8],[20,25]],[2,19,5,22]),[2,-1,4,6])
    def test_1854(self):
        solve=load_solution(1854)().maximumPopulation
        self.assertEqual(solve([[1993,1999],[2000,2010]]),1993)
        self.assertEqual(solve([[1950,1961],[1960,1971],[1970,1981]]),1960)
    def test_1855(self):
        solve=load_solution(1855)().maxDistance
        self.assertEqual(solve([55,30,5,4,2],[100,20,10,10,5]),2)
        self.assertEqual(solve([2,2,2],[10,10,1]),1)
        self.assertEqual(solve([5],[4]),0)
    def test_1856(self):
        solve=load_solution(1856)().maxSumMinProduct
        self.assertEqual(solve([1,2,3,2]),14)
        self.assertEqual(solve([2,3,3,1,2]),18)
        rng=random.Random(1856)
        for _ in range(30):
            a=[rng.randrange(1,10) for _ in range(10)]
            self.assertEqual(solve(a),max(min(a[i:j])*sum(a[i:j]) for i in range(len(a)) for j in range(i+1,len(a)+1)))
    def test_1857(self):
        solve=load_solution(1857)().largestPathValue
        self.assertEqual(solve('abaca',[[0,1],[0,2],[2,3],[3,4]]),3)
        self.assertEqual(solve('a',[[0,0]]),-1)
        self.assertEqual(solve('abc',[]),1)
    def test_1859(self):
        solve=load_solution(1859)().sortSentence
        self.assertEqual(solve('is2 sentence4 This1 a3'),'This is a sentence')
    def test_1860(self):
        solve=load_solution(1860)().memLeak
        self.assertEqual(solve(2,2),[3,1,0])
        self.assertEqual(solve(8,11),[6,0,4])
