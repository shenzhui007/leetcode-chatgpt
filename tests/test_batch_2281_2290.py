from itertools import product
import unittest
from tests.helpers import load_solution


class Batch2281To2290Tests(unittest.TestCase):
    def test_2281(self):
        solve = load_solution(2281)().totalStrength
        self.assertEqual(solve([1,3,1,2]), 44)
        for values in product(range(1,4), repeat=5):
            expected = sum(min(values[i:j])*sum(values[i:j]) for i in range(5) for j in range(i+1,6))
            self.assertEqual(solve(values), expected)

    def test_2283(self):
        solve = load_solution(2283)().digitCount
        self.assertTrue(solve('1210'))
        self.assertFalse(solve('030'))

    def test_2284(self):
        solve = load_solution(2284)().largestWordCount
        self.assertEqual(solve(['Hello user','I am fine','Thank you very much'],['Alice','Bob','Bob']), 'Bob')
        self.assertEqual(solve(['a b','c d'],['Alice','Bob']), 'Bob')

    def test_2285(self):
        solve = load_solution(2285)().maximumImportance
        self.assertEqual(solve(5,[[0,1],[1,2],[2,3],[0,2],[1,3],[2,4]]), 43)
        self.assertEqual(solve(4,[[0,1]]), 7)

    def test_2286(self):
        show = load_solution(2286,'BookMyShow')(2,5)
        self.assertEqual(show.gather(4,0), [0,0])
        self.assertEqual(show.gather(2,0), [])
        self.assertEqual(show.gather(2,1), [1,0])
        self.assertTrue(show.scatter(3,1))
        self.assertEqual(show.gather(1,1), [1,4])
        self.assertFalse(show.scatter(1,1))

    def test_2287(self):
        solve = load_solution(2287)().rearrangeCharacters
        self.assertEqual(solve('ilovecodingonleetcode','code'), 2)
        self.assertEqual(solve('abcba','abc'), 1)
        self.assertEqual(solve('aba','z'), 0)

    def test_2288(self):
        solve = load_solution(2288)().discountPrices
        self.assertEqual(solve('there are $1 $2 and 5$ candies in the shop',50),
                         'there are $0.50 $1.00 and 5$ candies in the shop')
        self.assertEqual(solve('$100 $10a $1',99), '$1.00 $10a $0.01')

    def test_2289(self):
        solve = load_solution(2289)().totalSteps
        self.assertEqual(solve([5,3,4,4,7,3,6,11,8,5,11]), 3)
        for values in product(range(3), repeat=6):
            rounds = 0
            current = list(values)
            while True:
                following = [current[0]] + [b for a,b in zip(current,current[1:]) if a <= b]
                if len(following) == len(current):
                    break
                rounds += 1
                current = following
            self.assertEqual(solve(values), rounds)

    def test_2290(self):
        solve = load_solution(2290)().minimumObstacles
        self.assertEqual(solve([[0,1,1],[1,1,0],[1,1,0]]), 2)
        self.assertEqual(solve([[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]), 0)
