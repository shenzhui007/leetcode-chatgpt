import unittest
from tests.helpers import load_solution

class Batch1341To1350Tests(unittest.TestCase):
    def test_1342(self):
        f=load_solution(1342)().numberOfSteps
        for n in range(100):
            x=n; c=0
            while x:
                x=x-1 if x%2 else x//2
                c+=1
            self.assertEqual(f(n),c)
    def test_1343(self):
        f=load_solution(1343)().numOfSubarrays
        self.assertEqual(f([2,2,2,2,5,5,5,8],3,4),3)
        self.assertEqual(f([1,1,1],1,1),3)
    def test_1344(self):
        f=load_solution(1344)().angleClock
        self.assertEqual(f(12,30),165)
        self.assertEqual(f(3,15),7.5)
        self.assertEqual(f(12,0),0)
    def test_1345(self):
        f=load_solution(1345)().minJumps
        self.assertEqual(f([100,-23,-23,404,100,23,23,23,3,404]),3)
        self.assertEqual(f([7]),0)
        self.assertEqual(f([7]*10000),1)
    def test_1346(self):
        f=load_solution(1346)().checkIfExist
        self.assertTrue(f([10,2,5,3]))
        self.assertTrue(f([0,0]))
        self.assertFalse(f([0,3,7]))
        self.assertTrue(f([-4,-2]))
    def test_1347(self):
        f=load_solution(1347)().minSteps
        self.assertEqual(f('bab','aba'),1)
        self.assertEqual(f('leetcode','practice'),5)
        self.assertEqual(f('anagram','mangaar'),0)
    def test_1348(self):
        h=load_solution(1348,'TweetCounts')()
        for t in (0,60,10,60):
            h.recordTweet('x',t)
        self.assertEqual(h.getTweetCountsPerFrequency('minute','x',0,60),[2,2])
        self.assertEqual(h.getTweetCountsPerFrequency('hour','x',0,210),[4])
        self.assertEqual(h.getTweetCountsPerFrequency('minute','missing',0,121),[0,0,0])
    def test_1349(self):
        f=load_solution(1349)().maxStudents
        self.assertEqual(f([list('#.##.#'),list('.####.'),list('#.##.#')]),4)
        self.assertEqual(f([list('.#'),list('##'),list('#.'),list('##'),list('.#')]),3)
        self.assertEqual(f([list('....'),list('....')]),4)
