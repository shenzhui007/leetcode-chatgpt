import unittest
from collections import Counter
from tests.helpers import load_solution


class Batch2041To2050Tests(unittest.TestCase):
    def test_2042(self):
        solve=load_solution(2042)().areNumbersAscending
        self.assertTrue(solve('1 box has 3 blue 4 red 6 green and 12 yellow marbles'))
        self.assertFalse(solve('hello world 5 x 5'))
    def test_2043(self):
        bank=load_solution(2043,'Bank')([10,100,20,50,30])
        self.assertTrue(bank.withdraw(3,10))
        self.assertTrue(bank.transfer(5,1,20))
        self.assertTrue(bank.deposit(5,20))
        self.assertFalse(bank.transfer(3,4,15))
        self.assertFalse(bank.transfer(1,6,5))
        self.assertTrue(bank.withdraw(1,30))
        self.assertFalse(bank.withdraw(10,50))
    def test_2044(self):
        solve=load_solution(2044)().countMaxOrSubsets
        self.assertEqual(solve([3,1]),2)
        self.assertEqual(solve([2,2,2]),7)
        self.assertEqual(solve([3,2,1,5]),6)
    def test_2045(self):
        solve=load_solution(2045)().secondMinimum
        self.assertEqual(solve(5,[[1,2],[1,3],[1,4],[3,4],[4,5]],3,5),13)
        self.assertEqual(solve(2,[[1,2]],3,2),11)
    def test_2047(self):
        solve=load_solution(2047)().countValidWords
        self.assertEqual(solve('cat and  dog'),3)
        self.assertEqual(solve('!this  1-s b8d!'),0)
        self.assertEqual(solve('alice and  bob are playing stone-game10'),5)
        self.assertEqual(solve('! a-b. a-! -a. a--b .,'),2)
    def test_2048(self):
        solve=load_solution(2048)().nextBeautifulNumber
        self.assertEqual(solve(1),22)
        self.assertEqual(solve(1000),1333)
        self.assertEqual(solve(3000),3133)
        self.assertEqual(solve(1000000),1224444)
        for n in range(0,100,7):
            m=n+1
            while not all(int(d)==c for d,c in Counter(str(m)).items()):
                m+=1
            self.assertEqual(solve(n),m)
    def test_2049(self):
        solve=load_solution(2049)().countHighestScoreNodes
        self.assertEqual(solve([-1,2,0,2,0]),3)
        self.assertEqual(solve([-1,2,0]),2)
        self.assertEqual(solve([-1]+list(range(4999))),2)
    def test_2050(self):
        solve=load_solution(2050)().minimumTime
        self.assertEqual(solve(3,[[1,3],[2,3]],[3,2,5]),8)
        self.assertEqual(solve(5,[[1,5],[2,5],[3,5],[3,4],[4,5]],[1,2,3,4,5]),12)
        self.assertEqual(solve(2,[],[2,3]),3)
