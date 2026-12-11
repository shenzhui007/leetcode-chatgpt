import unittest
from tests.helpers import load_solution


class Batch2151To2160Tests(unittest.TestCase):
    def test_2151(self):
        solve = load_solution(2151)().maximumGood
        self.assertEqual(solve([[2,1,2],[1,2,2],[2,0,2]]), 2)
        self.assertEqual(solve([[2,0],[0,2]]), 1)
        self.assertEqual(solve([[2,2],[2,2]]), 2)

    def test_2154(self):
        solve = load_solution(2154)().findFinalValue
        self.assertEqual(solve([5,3,6,1,12], 3), 24)
        self.assertEqual(solve([2,7,9], 4), 4)

    def test_2155(self):
        solve = load_solution(2155)().maxScoreIndices
        self.assertEqual(solve([0,0,1,0]), [2,4])
        self.assertEqual(solve([0,0,0]), [3])
        self.assertEqual(solve([1,1,1]), [0])

    def test_2156(self):
        solve = load_solution(2156)().subStrHash
        self.assertEqual(solve('leetcode', 7, 20, 2, 0), 'ee')
        self.assertEqual(solve('fbxzaad', 31, 100, 3, 32), 'fbx')
        text = 'abacabadabacaba'
        for power in (1,7,31):
            for modulo in (1,4,97):
                for width in (1,3,9):
                    windows = [text[i:i+width] for i in range(len(text)-width+1)]
                    lookup = {}
                    for window in windows:
                        value = sum((ord(c)-96)*power**i for i,c in enumerate(window)) % modulo
                        lookup.setdefault(value, window)
                    for value, expected in lookup.items():
                        self.assertEqual(solve(text,power,modulo,width,value), expected)

    def test_2157(self):
        solve = load_solution(2157)().groupStrings
        self.assertEqual(solve(['a','b','ab','cde']), [2,3])
        self.assertEqual(solve(['a','ab','abc']), [1,3])
        self.assertEqual(solve(['abc','bac','abd','ade','yx']), [2,4])

    def test_2160(self):
        solve = load_solution(2160)().minimumSum
        self.assertEqual(solve(2932), 52)
        self.assertEqual(solve(4009), 13)
