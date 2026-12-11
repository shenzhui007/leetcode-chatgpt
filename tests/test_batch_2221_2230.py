from itertools import combinations, product
import unittest
from tests.helpers import load_solution


class Batch2221To2230Tests(unittest.TestCase):
    def test_2221(self):
        solve = load_solution(2221)().triangularSum
        self.assertEqual(solve([1,2,3,4,5]), 8)
        self.assertEqual(solve([5]), 5)

    def test_2222(self):
        solve = load_solution(2222)().numberOfWays
        for bits in product('01',repeat=7):
            expected = sum(a == c and a != b for a,b,c in combinations(bits,3))
            self.assertEqual(solve(''.join(bits)), expected)

    def test_2223(self):
        solve = load_solution(2223)().sumScores
        self.assertEqual(solve('babab'), 9)
        for chars in product('ab',repeat=7):
            s = ''.join(chars)
            expected = 0
            for i in range(len(s)):
                for a,b in zip(s,s[i:]):
                    if a != b:
                        break
                    expected += 1
            self.assertEqual(solve(s), expected)

    def test_2224(self):
        solve = load_solution(2224)().convertTime
        self.assertEqual(solve('02:30','04:35'), 3)
        self.assertEqual(solve('11:00','11:01'), 1)
        self.assertEqual(solve('12:00','12:00'), 0)

    def test_2225(self):
        solve = load_solution(2225)().findWinners
        self.assertEqual(solve([[1,3],[2,3],[3,6],[5,6],[5,7],[4,5],[4,8],[4,9],[10,4],[10,9]]),
                         [[1,2,10],[4,5,7,8]])
        self.assertEqual(solve([[2,3],[1,3],[5,4],[6,4]]), [[1,2,5,6],[]])

    def test_2226(self):
        solve = load_solution(2226)().maximumCandies
        self.assertEqual(solve([5,8,6],3), 5)
        self.assertEqual(solve([2,5],11), 0)
        self.assertEqual(solve([4,7,5],4), 3)

    def test_2227(self):
        encrypter = load_solution(2227,'Encrypter')(['a','b','c','d'],['ei','zf','ei','am'],
                                                  ['abcd','acbd','adbc','badc','dacb','cadb','cbda','abad'])
        self.assertEqual(encrypter.encrypt('abcd'), 'eizfeiam')
        self.assertEqual(encrypter.decrypt('eizfeiam'), 2)
        self.assertEqual(encrypter.encrypt('abcx'), '')
        self.assertEqual(encrypter.decrypt('xxxx'), 0)
