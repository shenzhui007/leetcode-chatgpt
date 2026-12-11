import unittest
from tests.helpers import load_solution


class Batch2291To2300Tests(unittest.TestCase):
    def test_2293(self):
        solve = load_solution(2293)().minMaxGame
        self.assertEqual(solve([1,3,5,2,4,8,2,2]), 1)
        self.assertEqual(solve([3]), 3)
        self.assertEqual(solve([1,2,3,4]), 1)

    def test_2294(self):
        solve = load_solution(2294)().partitionArray
        self.assertEqual(solve([3,6,1,2,5],2), 2)
        self.assertEqual(solve([2,2,4,5],0), 3)

    def test_2295(self):
        solve = load_solution(2295)().arrayChange
        self.assertEqual(solve([1,2,4,6],[[1,3],[4,7],[6,1]]), [3,2,7,1])
        self.assertEqual(solve([1,2],[[1,3],[2,1],[3,2]]), [2,1])

    def test_2296(self):
        editor = load_solution(2296,'TextEditor')()
        editor.addText('leetcode')
        self.assertEqual(editor.deleteText(4), 4)
        editor.addText('practice')
        self.assertEqual(editor.cursorRight(3), 'etpractice')
        self.assertEqual(editor.cursorLeft(8), 'leet')
        self.assertEqual(editor.deleteText(10), 4)
        self.assertEqual(editor.cursorLeft(2), '')
        self.assertEqual(editor.cursorRight(6), 'practi')
        editor.addText('X')
        self.assertEqual(editor.cursorRight(3), 'practiXce')

    def test_2299(self):
        solve = load_solution(2299)().strongPasswordCheckerII
        self.assertTrue(solve('IloveLe3tcode!'))
        self.assertFalse(solve('Me+You--IsMyDream'))
        self.assertFalse(solve('1aB!'))
        self.assertFalse(solve('abcDEF123'))

    def test_2300(self):
        solve = load_solution(2300)().successfulPairs
        self.assertEqual(solve([5,1,3],[1,2,3,4,5],7), [4,0,3])
        self.assertEqual(solve([3,1,2],[8,5,8],16), [2,0,2])
