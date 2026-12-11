import unittest

from tests.helpers import TreeNode, load_solution, tree_values


class Iterator:
    def __init__(self, values):
        self.values = values
        self.position = 0

    def hasNext(self):
        return self.position < len(self.values)

    def next(self):
        value = self.values[self.position]
        self.position += 1
        return value


class Legacy251To300Tests(unittest.TestCase):
    def test_257(self):
        root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3))
        solve = load_solution(257)().binaryTreePaths
        self.assertCountEqual(solve(root), ['1->2->5', '1->3'])

    def test_258(self):
        solve = load_solution(258)().addDigits
        self.assertEqual(solve(38), 2)
        self.assertEqual(solve(0), 0)

    def test_260(self):
        solve = load_solution(260)().singleNumber
        self.assertCountEqual(solve([7, -3, 4, 7, 0, 4]), [-3, 0])

    def test_263(self):
        solve = load_solution(263)().isUgly
        self.assertTrue(solve(30))
        self.assertFalse(solve(14))
        self.assertFalse(solve(0))

    def test_264(self):
        solve = load_solution(264)().nthUglyNumber
        self.assertEqual(solve(10), 12)
        self.assertEqual(solve(1), 1)

    def test_268(self):
        solve = load_solution(268)().missingNumber
        self.assertEqual(solve([2, 0, 3]), 1)
        self.assertEqual(solve([0, 1]), 2)

    def test_273(self):
        solve = load_solution(273)().numberToWords
        self.assertEqual(solve(1_000_001_015), 'One Billion One Thousand Fifteen')
        self.assertEqual(solve(0), 'Zero')

    def test_274(self):
        self.assertEqual(load_solution(274)().hIndex([3, 0, 6, 1, 5]), 3)

    def test_275(self):
        solve = load_solution(275)().hIndex
        self.assertEqual(solve([0, 1, 3, 5, 6]), 3)
        self.assertEqual(solve([0, 0]), 0)

    def test_278(self):
        for bad in (1, 6, 10):
            solve = load_solution(278, isBadVersion=lambda n: n >= bad)().firstBadVersion
            self.assertEqual(solve(10), bad)

    def test_279(self):
        solve = load_solution(279)().numSquares
        self.assertEqual(solve(12), 3)
        self.assertEqual(solve(13), 2)

    def test_282(self):
        solve = load_solution(282)().addOperators
        self.assertCountEqual(solve('105', 5), ['1*0+5', '10-5'])
        self.assertCountEqual(solve('232', 8), ['2+3*2', '2*3+2'])

    def test_283(self):
        nums = [0, 1, 0, -3, 12]
        load_solution(283)().moveZeroes(nums)
        self.assertEqual(nums, [1, -3, 12, 0, 0])

    def test_284(self):
        iterator = load_solution(284, 'PeekingIterator')(Iterator([0, 7]))
        self.assertTrue(iterator.hasNext())
        self.assertEqual(iterator.peek(), 0)
        self.assertEqual(iterator.peek(), 0)
        self.assertEqual(iterator.next(), 0)
        self.assertEqual(iterator.next(), 7)
        self.assertFalse(iterator.hasNext())

    def test_287(self):
        solve = load_solution(287)().findDuplicate
        self.assertEqual(solve([1, 3, 4, 2, 2]), 2)
        self.assertEqual(solve([3, 3, 3, 3]), 3)

    def test_289(self):
        board = [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
        load_solution(289)().gameOfLife(board)
        self.assertEqual(board, [[0, 0, 0], [1, 1, 1], [0, 0, 0]])

    def test_290(self):
        solve = load_solution(290)().wordPattern
        self.assertTrue(solve('abba', 'cat dog dog cat'))
        self.assertFalse(solve('ab', 'dog dog'))

    def test_292(self):
        solve = load_solution(292)().canWinNim
        self.assertFalse(solve(8))
        self.assertTrue(solve(9))

    def test_295(self):
        stream = load_solution(295, 'MedianFinder')()
        for value, expected in [(5, 5), (2, 3.5), (-9, 2), (4, 3), (2, 2)]:
            stream.addNum(value)
            self.assertEqual(stream.findMedian(), expected)

    def test_297(self):
        codec = load_solution(297, 'Codec')()
        root = TreeNode(7, TreeNode(-3, None, TreeNode(2)), TreeNode(7))
        encoded = '7,-3,#,2,#,#,7,#,#,'
        self.assertEqual(codec.serialize(root), encoded)
        self.assertEqual(tree_values(codec.deserialize(encoded)), tree_values(root))
        self.assertEqual(codec.serialize(None), '#,')
        self.assertIsNone(codec.deserialize('#,'))
        root = None
        for i in range(1200):
            root = TreeNode(i, root)
        node = codec.deserialize(codec.serialize(root))
        for value in reversed(range(1200)):
            self.assertEqual(node.val, value)
            self.assertIsNone(node.right)
            node = node.left
        self.assertIsNone(node)

    def test_299(self):
        solve = load_solution(299)().getHint
        self.assertEqual(solve('1807', '7810'), '1A3B')
        self.assertEqual(solve('1123', '0111'), '1A1B')

    def test_300(self):
        solve = load_solution(300)().lengthOfLIS
        self.assertEqual(solve([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(solve([4, 4, 4]), 1)
