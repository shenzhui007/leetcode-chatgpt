"""Regression cases for the original solutions to problems 101–200."""

import unittest

from tests.helpers import ListNode, TreeNode, linked_list, list_values, load_solution, tree_values


class NextNode(TreeNode):
    def __init__(self, val, left=None, right=None):
        super().__init__(val, left, right)
        self.next = None


class GraphNode:
    def __init__(self, val, neighbors=None):
        self.val = val
        self.neighbors = [] if neighbors is None else neighbors


class RandomNode(ListNode):
    def __init__(self, val, next=None, random=None):
        super().__init__(val, next)
        self.random = random


class Legacy0101To0200Tests(unittest.TestCase):
    def test_101(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3)), TreeNode(2, None, TreeNode(3)))
        solve = load_solution(101)().isSymmetric
        self.assertTrue(solve(root))
        root.right.right.val = 4
        self.assertFalse(solve(root))

    def test_102(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3)), TreeNode(4))
        self.assertEqual(load_solution(102)().levelOrder(root), [[1], [2, 4], [3]])

    def test_103(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3, TreeNode(5)))
        self.assertEqual(load_solution(103)().zigzagLevelOrder(root), [[1], [3, 2], [4, 5]])

    def test_104(self):
        depth = load_solution(104)().maxDepth
        root = TreeNode(1, TreeNode(2, TreeNode(3)), TreeNode(4))
        self.assertEqual(depth(root), 3)
        self.assertEqual(depth(None), 0)
        root = None
        for i in range(1200):
            root = TreeNode(i, root)
        self.assertEqual(depth(root), 1200)

    def test_105(self):
        build = load_solution(105)().buildTree
        root = build([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
        self.assertEqual(tree_values(root), (3, (9, None, None), (20, (15, None, None), (7, None, None))))
        node = build(list(range(1200)), list(range(1200)))
        for value in range(1200):
            self.assertEqual(node.val, value)
            self.assertIsNone(node.left)
            node = node.right
        self.assertIsNone(node)

    def test_106(self):
        build = load_solution(106)().buildTree
        root = build([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])
        self.assertEqual(tree_values(root), (3, (9, None, None), (20, (15, None, None), (7, None, None))))
        node = build(list(range(1200)), list(reversed(range(1200))))
        for value in range(1200):
            self.assertEqual(node.val, value)
            self.assertIsNone(node.left)
            node = node.right
        self.assertIsNone(node)

    def test_107(self):
        root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4)))
        self.assertEqual(load_solution(107)().levelOrderBottom(root), [[4], [2, 3], [1]])

    def test_108(self):
        root = load_solution(108)().sortedArrayToBST([-5, 0, 3])
        self.assertEqual(tree_values(root), (0, (-5, None, None), (3, None, None)))

    def test_109(self):
        root = load_solution(109)().sortedListToBST(linked_list([-5, 0, 3]))
        self.assertEqual(tree_values(root), (0, (-5, None, None), (3, None, None)))

    def test_110(self):
        solve = load_solution(110)().isBalanced
        self.assertFalse(solve(TreeNode(1, TreeNode(2, TreeNode(3)))))
        self.assertTrue(solve(TreeNode(1, TreeNode(2))))

    def test_111(self):
        root = TreeNode(1, TreeNode(2, None, TreeNode(3)))
        self.assertEqual(load_solution(111)().minDepth(root), 3)

    def test_112(self):
        root = TreeNode(1, TreeNode(2), TreeNode(3))
        solve = load_solution(112)().hasPathSum
        self.assertTrue(solve(root, 4))
        self.assertFalse(solve(root, 1))

    def test_113(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(7)), TreeNode(5))
        self.assertCountEqual(load_solution(113)().pathSum(root, 6), [[1, 2, 3], [1, 5]])

    def test_114(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(5))
        load_solution(114)().flatten(root)
        node = root
        for value in [1, 2, 3, 4, 5]:
            self.assertEqual(node.val, value)
            self.assertIsNone(node.left)
            node = node.right
        self.assertIsNone(node)

    def test_115(self):
        self.assertEqual(load_solution(115)().numDistinct("babgbag", "bag"), 5)

    def test_116(self):
        root = NextNode(1, NextNode(2, NextNode(4), NextNode(5)), NextNode(3, NextNode(6), NextNode(7)))
        result = load_solution(116, Node=NextNode)().connect(root)
        self.assertIs(result, root)
        self.assertIs(root.left.next, root.right)
        self.assertIs(root.left.right.next, root.right.left)
        self.assertIsNone(root.right.right.next)

    def test_117(self):
        root = NextNode(1, NextNode(2, None, NextNode(5)), NextNode(3, NextNode(6)))
        result = load_solution(117, Node=NextNode)().connect(root)
        self.assertIs(result, root)
        self.assertIs(root.left.next, root.right)
        self.assertIs(root.left.right.next, root.right.left)
        self.assertIsNone(root.right.left.next)

    def test_118(self):
        self.assertEqual(load_solution(118)().generate(4), [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]])

    def test_119(self):
        self.assertEqual(load_solution(119)().getRow(4), [1, 4, 6, 4, 1])

    def test_120(self):
        triangle = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
        self.assertEqual(load_solution(120)().minimumTotal(triangle), 11)

    def test_121(self):
        solve = load_solution(121)().maxProfit
        self.assertEqual(solve([7, 1, 5, 3, 6, 4]), 5)
        self.assertEqual(solve([4, 3, 2]), 0)

    def test_122(self):
        self.assertEqual(load_solution(122)().maxProfit([7, 1, 5, 3, 6, 4]), 7)

    def test_123(self):
        self.assertEqual(load_solution(123)().maxProfit([3, 3, 5, 0, 0, 3, 1, 4]), 6)

    def test_124(self):
        root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertEqual(load_solution(124)().maxPathSum(root), 42)
        self.assertEqual(load_solution(124)().maxPathSum(TreeNode(-3)), -3)

    def test_125(self):
        solve = load_solution(125)().isPalindrome
        self.assertTrue(solve("A man, a plan, a canal: Panama"))
        self.assertFalse(solve("0P"))

    def test_127(self):
        solve = load_solution(127)().ladderLength
        self.assertEqual(solve("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]), 5)
        self.assertEqual(solve("hit", "cog", ["hot", "dot", "dog"]), 0)

    def test_128(self):
        self.assertEqual(load_solution(128)().longestConsecutive([100, 4, 200, 1, 3, 2, 1]), 4)

    def test_129(self):
        root = TreeNode(4, TreeNode(9, TreeNode(5), TreeNode(1)), TreeNode(0))
        self.assertEqual(load_solution(129)().sumNumbers(root), 1026)

    def test_130(self):
        board = [list(row) for row in ("XXXX", "XOOX", "XXOX", "XOXX")]
        load_solution(130)().solve(board)
        self.assertEqual(["".join(row) for row in board], ["XXXX", "XXXX", "XXXX", "XOXX"])

    def test_131(self):
        self.assertCountEqual(load_solution(131)().partition("aab"), [["a", "a", "b"], ["aa", "b"]])

    def test_132(self):
        solve = load_solution(132)().minCut
        self.assertEqual(solve("aab"), 1)
        self.assertEqual(solve("ababa"), 0)

    def test_133(self):
        first, second = GraphNode(1), GraphNode(2)
        first.neighbors.append(second)
        second.neighbors.append(first)
        clone = load_solution(133, Node=GraphNode)().cloneGraph(first)
        self.assertIsNot(clone, first)
        self.assertEqual(clone.val, 1)
        self.assertEqual([node.val for node in clone.neighbors], [2])
        self.assertIsNot(clone.neighbors[0], second)
        self.assertEqual(clone.neighbors[0].neighbors, [clone])

    def test_134(self):
        solve = load_solution(134)().canCompleteCircuit
        self.assertEqual(solve([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)
        self.assertEqual(solve([2, 3, 4], [3, 4, 3]), -1)

    def test_135(self):
        solve = load_solution(135)().candy
        self.assertEqual(solve([1, 0, 2]), 5)
        self.assertEqual(solve([1, 2, 2]), 4)

    def test_136(self):
        self.assertEqual(load_solution(136)().singleNumber([4, 1, 2, 1, 2]), 4)

    def test_137(self):
        self.assertEqual(load_solution(137)().singleNumber([3, 3, 3, -1]), -1)

    def test_138(self):
        head = RandomNode(7, RandomNode(3))
        head.random = head.next
        head.next.random = head
        clone = load_solution(138, Node=RandomNode)().copyRandomList(head)
        self.assertEqual(list_values(clone), [7, 3])
        self.assertIsNot(clone, head)
        self.assertIsNot(clone.next, head.next)
        self.assertIs(clone.random, clone.next)
        self.assertIs(clone.next.random, clone)
        self.assertIs(head.random, head.next)

    def test_139(self):
        solve = load_solution(139)().wordBreak
        self.assertTrue(solve("applepenapple", ["apple", "pen"]))
        self.assertFalse(solve("catsandog", ["cats", "dog", "sand", "and", "cat"]))

    def test_140(self):
        result = load_solution(140)().wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"])
        self.assertCountEqual(result, ["cat sand dog", "cats and dog"])

    def test_141(self):
        head = linked_list([1, 2, 3])
        solve = load_solution(141)().hasCycle
        self.assertFalse(solve(head))
        head.next.next.next = head.next
        self.assertTrue(solve(head))

    def test_142(self):
        head = linked_list([3, 2, 2, 4])
        head.next.next.next.next = head.next
        self.assertIs(load_solution(142)().detectCycle(head), head.next)

    def test_143(self):
        head = linked_list([1, 2, 3, 4, 5])
        load_solution(143)().reorderList(head)
        self.assertEqual(list_values(head), [1, 5, 2, 4, 3])

    def test_144(self):
        root = TreeNode(1, None, TreeNode(2, TreeNode(3)))
        self.assertEqual(load_solution(144)().preorderTraversal(root), [1, 2, 3])

    def test_145(self):
        root = TreeNode(1, None, TreeNode(2, TreeNode(3)))
        self.assertEqual(load_solution(145)().postorderTraversal(root), [3, 2, 1])

    def test_146(self):
        cache = load_solution(146, "LRUCache")(2)
        cache.put(1, 2)
        cache.put(2, 3)
        cache.put(1, 4)
        cache.put(3, 5)
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(1), 4)
        self.assertEqual(cache.get(3), 5)

    def test_147(self):
        result = load_solution(147)().insertionSortList(linked_list([4, 2, 1, 3, 1]))
        self.assertEqual(list_values(result), [1, 1, 2, 3, 4])

    def test_148(self):
        result = load_solution(148)().sortList(linked_list([-1, 5, 3, 4, 0]))
        self.assertEqual(list_values(result), [-1, 0, 3, 4, 5])

    def test_149(self):
        solve = load_solution(149)().maxPoints
        self.assertEqual(solve([[2, 3], [2, 5], [2, 7], [0, 0]]), 3)
        self.assertEqual(solve([[0, 0], [1, 1], [2, 2], [3, 3]]), 4)

    def test_150(self):
        solve = load_solution(150)().evalRPN
        self.assertEqual(solve(["4", "13", "5", "/", "+"]), 6)
        self.assertEqual(solve(["-7", "3", "/"]), -2)

    def test_151(self):
        self.assertEqual(load_solution(151)().reverseWords("  a good   example  "), "example good a")

    def test_152(self):
        self.assertEqual(load_solution(152)().maxProduct([-2, 3, -4, 0, -7]), 24)

    def test_153(self):
        self.assertEqual(load_solution(153)().findMin([4, 5, 6, 7, 0, 1, 2]), 0)

    def test_154(self):
        self.assertEqual(load_solution(154)().findMin([2, 2, 2, 0, 1, 2]), 0)

    def test_155(self):
        stack = load_solution(155, "MinStack")()
        for value in [4, 1, 1, 3]:
            stack.push(value)
        self.assertEqual(stack.top(), 3)
        stack.pop()
        stack.pop()
        self.assertEqual(stack.getMin(), 1)
        stack.pop()
        self.assertEqual(stack.getMin(), 4)

    def test_160(self):
        tail = linked_list([8, 4, 5])
        left = ListNode(3, tail)
        right = ListNode(3, ListNode(1, tail))
        self.assertIs(load_solution(160)().getIntersectionNode(left, right), tail)

    def test_162(self):
        self.assertEqual(load_solution(162)().findPeakElement([1, 2, 3, 1]), 2)

    def test_164(self):
        self.assertEqual(load_solution(164)().maximumGap([100, 3, 1, 6, 9]), 91)

    def test_165(self):
        solve = load_solution(165)().compareVersion
        self.assertEqual(solve("1.01", "1.1.0"), 0)
        self.assertEqual(solve("1.10", "1.2"), 1)

    def test_166(self):
        solve = load_solution(166)().fractionToDecimal
        self.assertEqual(solve(1, 6), "0.1(6)")
        self.assertEqual(solve(-50, 8), "-6.25")

    def test_167(self):
        self.assertEqual(load_solution(167)().twoSum([-2, 0, 1, 4], 2), [1, 4])

    def test_168(self):
        solve = load_solution(168)().convertToTitle
        self.assertEqual(solve(26), "Z")
        self.assertEqual(solve(703), "AAA")

    def test_169(self):
        self.assertEqual(load_solution(169)().majorityElement([2, 2, 1, 1, 1, 2, 2]), 2)

    def test_171(self):
        self.assertEqual(load_solution(171)().titleToNumber("ZY"), 701)

    def test_172(self):
        self.assertEqual(load_solution(172)().trailingZeroes(125), 31)

    def test_173(self):
        root = TreeNode(7, TreeNode(3), TreeNode(15, TreeNode(9), TreeNode(20)))
        iterator = load_solution(173, "BSTIterator")(root)
        for value in [3, 7, 9, 15, 20]:
            self.assertTrue(iterator.hasNext())
            self.assertEqual(iterator.next(), value)
        self.assertFalse(iterator.hasNext())

    def test_174(self):
        grid = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]
        self.assertEqual(load_solution(174)().calculateMinimumHP(grid), 7)

    def test_179(self):
        solve = load_solution(179)().largestNumber
        self.assertEqual(solve([3, 30, 34, 5, 9]), "9534330")
        self.assertEqual(solve([0, 0]), "0")

    def test_187(self):
        result = load_solution(187)().findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT")
        self.assertCountEqual(result, ["AAAAACCCCC", "CCCCCAAAAA"])

    def test_188(self):
        solve = load_solution(188)().maxProfit
        self.assertEqual(solve(2, [3, 2, 6, 5, 0, 3]), 7)
        self.assertEqual(solve(4, [1, 3, 2, 6]), 6)

    def test_189(self):
        values = [1, 2, 3, 4]
        load_solution(189)().rotate(values, 6)
        self.assertEqual(values, [3, 4, 1, 2])

    def test_190(self):
        self.assertEqual(load_solution(190)().reverseBits(43261596), 964176192)

    def test_191(self):
        self.assertEqual(load_solution(191)().hammingWeight(0b101101), 4)

    def test_198(self):
        self.assertEqual(load_solution(198)().rob([2, 7, 9, 3, 1]), 12)

    def test_199(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        self.assertEqual(load_solution(199)().rightSideView(root), [1, 3, 4])

    def test_200(self):
        solve = load_solution(200)().numIslands
        self.assertEqual(solve([list(row) for row in ("110", "010", "101")]), 3)
        self.assertEqual(solve([["1"] * 40 for _ in range(40)]), 1)
