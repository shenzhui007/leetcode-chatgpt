import unittest
from tests.helpers import load_solution


class Batch2241To2250Tests(unittest.TestCase):
    def test_2241(self):
        atm = load_solution(2241,'ATM')()
        atm.deposit([0,0,1,2,1])
        self.assertEqual(atm.withdraw(600), [0,0,1,0,1])
        atm.deposit([0,1,0,1,1])
        self.assertEqual(atm.withdraw(600), [-1])
        self.assertEqual(atm.withdraw(550), [0,1,0,0,1])

    def test_2242(self):
        solve = load_solution(2242)().maximumScore
        self.assertEqual(solve([5,2,9,8,4],[[0,1],[1,2],[2,3],[0,2],[1,3],[2,4]]), 24)
        self.assertEqual(solve([9,20,6,4,11,12],[[0,3],[5,3],[2,4],[1,3]]), -1)

    def test_2243(self):
        solve = load_solution(2243)().digitSum
        self.assertEqual(solve('11111222223',3), '135')
        self.assertEqual(solve('00000000',3), '000')

    def test_2244(self):
        solve = load_solution(2244)().minimumRounds
        self.assertEqual(solve([2,2,3,3,2,4,4,4,4,4]), 4)
        self.assertEqual(solve([2,3,3]), -1)

    def test_2245(self):
        solve = load_solution(2245)().maxTrailingZeros
        self.assertEqual(solve([[23,17,15,3,20],[8,1,20,27,11],[9,4,6,2,21],
                                [40,9,1,10,6],[22,7,4,5,3]]), 3)
        self.assertEqual(solve([[5,25,4]]), 2)
        self.assertEqual(solve([[1000]]), 3)
        self.assertEqual(solve([[4,3],[5,10]]), 2)

    def test_2246(self):
        solve = load_solution(2246)().longestPath
        self.assertEqual(solve([-1,0,0,1,1,2],'abacbe'), 3)
        self.assertEqual(solve([-1,0,0,0],'aabc'), 3)
        self.assertEqual(solve([-1,2,0,1],'abaa'), 3)

    def test_2248(self):
        solve = load_solution(2248)().intersection
        self.assertEqual(solve([[3,1,2,4,5],[1,2,3,4],[3,4,5,6]]), [3,4])
        self.assertEqual(solve([[1,2,3],[4,5,6]]), [])

    def test_2249(self):
        solve = load_solution(2249)().countLatticePoints
        self.assertEqual(solve([[2,2,1]]), 5)
        self.assertEqual(solve([[2,2,2],[3,4,1]]), 16)

    def test_2250(self):
        solve = load_solution(2250)().countRectangles
        self.assertEqual(solve([[1,2],[2,3],[2,5]],[[2,1],[1,4]]), [2,1])
        self.assertEqual(solve([[1,1],[2,2],[3,3]],[[1,3],[1,1]]), [1,3])
