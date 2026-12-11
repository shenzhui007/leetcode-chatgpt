"""Regression cases for the original solutions to problems 201–250."""

import unittest

from tests.helpers import TreeNode, linked_list, list_values, load_solution, tree_values


class Legacy0201To0250Tests(unittest.TestCase):
    def test_201(self):
        self.assertEqual(load_solution(201)().rangeBitwiseAnd(5, 7), 4)

    def test_202(self):
        solve = load_solution(202)().isHappy
        self.assertTrue(solve(19))
        self.assertFalse(solve(2))

    def test_203(self):
        result = load_solution(203)().removeElements(linked_list([6, 6, 1, 2, 6, 3, 6]), 6)
        self.assertEqual(list_values(result), [1, 2, 3])

    def test_204(self):
        solve = load_solution(204)().countPrimes
        self.assertEqual(solve(11), 4)
        self.assertEqual(solve(0), 0)

    def test_205(self):
        solve = load_solution(205)().isIsomorphic
        self.assertTrue(solve("paper", "title"))
        self.assertFalse(solve("ab", "aa"))

    def test_206(self):
        result = load_solution(206)().reverseList(linked_list([1, 2, 3]))
        self.assertEqual(list_values(result), [3, 2, 1])

    def test_207(self):
        solve = load_solution(207)().canFinish
        self.assertTrue(solve(3, [[1, 0], [2, 1]]))
        self.assertFalse(solve(3, [[1, 0], [2, 1], [1, 2]]))

    def test_208(self):
        trie = load_solution(208, "Trie")()
        trie.insert("apple")
        self.assertTrue(trie.search("apple"))
        self.assertFalse(trie.search("app"))
        self.assertTrue(trie.startsWith("app"))
        trie.insert("app")
        self.assertTrue(trie.search("app"))

    def test_209(self):
        solve = load_solution(209)().minSubArrayLen
        self.assertEqual(solve(7, [2, 3, 1, 2, 4, 3]), 2)
        self.assertEqual(solve(10, [2, 3, 4]), 0)

    def test_210(self):
        solve = load_solution(210)().findOrder
        self.assertEqual(solve(3, [[0, 2], [1, 0]]), [2, 0, 1])
        self.assertEqual(solve(2, [[0, 1], [1, 0]]), [])

    def test_211(self):
        dictionary = load_solution(211, "WordDictionary")()
        for word in ["bad", "dad", "mad"]:
            dictionary.addWord(word)
        self.assertTrue(dictionary.search(".ad"))
        self.assertTrue(dictionary.search("b.."))
        self.assertFalse(dictionary.search("pad"))
        self.assertFalse(dictionary.search("ba"))

    def test_212(self):
        board = [list(row) for row in ("oaan", "etae", "ihkr", "iflv")]
        result = load_solution(212)().findWords(board, ["oath", "pea", "eat", "rain"])
        self.assertCountEqual(result, ["eat", "oath"])

    def test_213(self):
        solve = load_solution(213)().rob
        self.assertEqual(solve([2, 3, 2]), 3)
        self.assertEqual(solve([1, 2, 3, 1]), 4)

    def test_214(self):
        solve = load_solution(214)().shortestPalindrome
        self.assertEqual(solve("aacecaaa"), "aaacecaaa")
        self.assertEqual(solve("abcd"), "dcbabcd")

    def test_215(self):
        solve = load_solution(215)().findKthLargest
        self.assertEqual(solve([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)
        self.assertEqual(solve([7] * 1400, 1), 7)
        self.assertEqual(solve(list(range(1500)), 1), 1499)

    def test_216(self):
        result = load_solution(216)().combinationSum3(3, 9)
        self.assertCountEqual([sorted(group) for group in result], [[1, 2, 6], [1, 3, 5], [2, 3, 4]])

    def test_217(self):
        solve = load_solution(217)().containsDuplicate
        self.assertTrue(solve([1, 2, 3, 1]))
        self.assertFalse(solve([1, 2, 3]))

    def test_218(self):
        solve = load_solution(218)().getSkyline
        self.assertEqual(solve([[0, 2, 3], [2, 5, 3]]), [[0, 3], [5, 0]])
        result = solve([[1, 5, 3], [2, 4, 6], [5, 7, 2]])
        self.assertEqual(result, [[1, 3], [2, 6], [4, 3], [5, 2], [7, 0]])

    def test_219(self):
        solve = load_solution(219)().containsNearbyDuplicate
        self.assertTrue(solve([1, 2, 3, 1], 3))
        self.assertFalse(solve([1, 2, 3, 1], 2))

    def test_220(self):
        solve = load_solution(220)().containsNearbyAlmostDuplicate
        self.assertTrue(solve([-3, -1, 0], 1, 1))
        self.assertFalse(solve([1, 5, 9, 1, 5, 9], 2, 3))

    def test_221(self):
        matrix = [list(row) for row in ("10100", "10111", "11111", "10010")]
        self.assertEqual(load_solution(221)().maximalSquare(matrix), 4)

    def test_222(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6)))
        self.assertEqual(load_solution(222)().countNodes(root), 6)

    def test_223(self):
        self.assertEqual(load_solution(223)().computeArea(-3, 0, 3, 4, 0, -1, 9, 2), 45)

    def test_224(self):
        solve = load_solution(224)().calculate
        self.assertEqual(solve("(1+(4+5+2)-3)+(6+8)"), 23)
        self.assertEqual(solve("-(2 - (1 - 5))"), -6)

    def test_225(self):
        stack = load_solution(225, "MyStack")()
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.top(), 2)
        self.assertEqual(stack.pop(), 2)
        self.assertFalse(stack.empty())
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.empty())

    def test_226(self):
        root = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3))
        result = load_solution(226)().invertTree(root)
        self.assertEqual(tree_values(result), (1, (3, None, None), (2, (4, None, None), None)))

    def test_227(self):
        solve = load_solution(227)().calculate
        self.assertEqual(solve(" 3+5 / 2 "), 5)
        self.assertEqual(solve("14-3/2*4"), 10)

    def test_228(self):
        result = load_solution(228)().summaryRanges([0, 1, 2, 4, 5, 7])
        self.assertEqual(result, ["0->2", "4->5", "7"])

    def test_229(self):
        result = load_solution(229)().majorityElement([1, 1, 1, 3, 3, 2, 2, 2])
        self.assertCountEqual(result, [1, 2])

    def test_230(self):
        root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
        self.assertEqual(load_solution(230)().kthSmallest(root, 2), 2)

    def test_231(self):
        solve = load_solution(231)().isPowerOfTwo
        self.assertTrue(solve(1))
        self.assertFalse(solve(0))
        self.assertFalse(solve(-16))

    def test_232(self):
        queue = load_solution(232, "MyQueue")()
        queue.push(1)
        queue.push(2)
        self.assertEqual(queue.peek(), 1)
        self.assertEqual(queue.pop(), 1)
        queue.push(3)
        self.assertEqual(queue.pop(), 2)
        self.assertFalse(queue.empty())
        self.assertEqual(queue.pop(), 3)
        self.assertTrue(queue.empty())

    def test_233(self):
        solve = load_solution(233)().countDigitOne
        self.assertEqual(solve(13), 6)
        self.assertEqual(solve(100), 21)

    def test_234(self):
        solve = load_solution(234)().isPalindrome
        self.assertTrue(solve(linked_list([1, 2, 1])))
        self.assertFalse(solve(linked_list([1, 2, 1, 2])))

    def test_235(self):
        root = TreeNode(6, TreeNode(2, TreeNode(0), TreeNode(4)), TreeNode(8))
        solve = load_solution(235)().lowestCommonAncestor
        self.assertIs(solve(root, root.left, root.left.right), root.left)
        self.assertIs(solve(root, root.left.left, root.right), root)

    def test_236(self):
        root = TreeNode(3, TreeNode(5, TreeNode(6), TreeNode(2)), TreeNode(1))
        solve = load_solution(236)().lowestCommonAncestor
        self.assertIs(solve(root, root.left.left, root.left.right), root.left)
        self.assertIs(solve(root, root.left, root.right), root)

    def test_237(self):
        head = linked_list([4, 5, 1, 9])
        load_solution(237)().deleteNode(head.next)
        self.assertEqual(list_values(head), [4, 1, 9])

    def test_238(self):
        solve = load_solution(238)().productExceptSelf
        self.assertEqual(solve([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])
        self.assertEqual(solve([1, 2, 3, 4]), [24, 12, 8, 6])

    def test_239(self):
        result = load_solution(239)().maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3)
        self.assertEqual(result, [3, 3, 5, 5, 6, 7])

    def test_240(self):
        matrix = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
        solve = load_solution(240)().searchMatrix
        self.assertTrue(solve(matrix, 6))
        self.assertFalse(solve(matrix, 10))

    def test_241(self):
        result = load_solution(241)().diffWaysToCompute("2*3-4*5")
        self.assertCountEqual(result, [-34, -14, -10, -10, 10])

    def test_242(self):
        solve = load_solution(242)().isAnagram
        self.assertTrue(solve("anagram", "nagaram"))
        self.assertFalse(solve("rat", "car"))
