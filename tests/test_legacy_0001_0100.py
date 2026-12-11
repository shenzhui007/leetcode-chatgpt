"""Regression cases for the original solutions to problems 1–100."""

from itertools import combinations, permutations
import unittest

from tests.helpers import TreeNode, linked_list, list_values, load_solution, tree_values


class Legacy0001To0100Tests(unittest.TestCase):
    def test_1(self):
        self.assertCountEqual(load_solution(1)().twoSum([3, 2, 4], 6), [1, 2])

    def test_2(self):
        result = load_solution(2)().addTwoNumbers(linked_list([2, 4, 3]), linked_list([5, 6, 4]))
        self.assertEqual(list_values(result), [7, 0, 8])

    def test_3(self):
        solve = load_solution(3)().lengthOfLongestSubstring
        self.assertEqual(solve("abba"), 2)
        self.assertEqual(solve(""), 0)

    def test_4(self):
        solve = load_solution(4)().findMedianSortedArrays
        self.assertEqual(solve([1, 3], [2, 4]), 2.5)
        self.assertEqual(solve([], [2]), 2)

    def test_5(self):
        self.assertEqual(load_solution(5)().longestPalindrome("cbbd"), "bb")

    def test_6(self):
        self.assertEqual(load_solution(6)().convert("PAYPALISHIRING", 4), "PINALSIGYAHRPI")

    def test_7(self):
        solve = load_solution(7)().reverse
        self.assertEqual(solve(-120), -21)
        self.assertEqual(solve(1534236469), 0)

    def test_8(self):
        solve = load_solution(8)().myAtoi
        self.assertEqual(solve("   -0042a1"), -42)
        self.assertEqual(solve("91283472332"), 2**31 - 1)
        self.assertEqual(solve("+-2"), 0)

    def test_9(self):
        solve = load_solution(9)().isPalindrome
        self.assertTrue(solve(1001))
        self.assertFalse(solve(-121))

    def test_10(self):
        solve = load_solution(10)().isMatch
        self.assertTrue(solve("aab", "c*a*b"))
        self.assertFalse(solve("mississippi", "mis*is*p*."))

    def test_11(self):
        self.assertEqual(load_solution(11)().maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)

    def test_12(self):
        self.assertEqual(load_solution(12)().intToRoman(1994), "MCMXCIV")

    def test_13(self):
        self.assertEqual(load_solution(13)().romanToInt("XLIX"), 49)

    def test_14(self):
        self.assertEqual(load_solution(14)().longestCommonPrefix(["flower", "flow", "flight"]), "fl")

    def test_15(self):
        result = load_solution(15)().threeSum([-1, 0, 1, 2, -1, -4])
        self.assertCountEqual([sorted(triple) for triple in result], [[-1, -1, 2], [-1, 0, 1]])

    def test_16(self):
        self.assertEqual(load_solution(16)().threeSumClosest([-1, 2, 1, -4], 1), 2)

    def test_17(self):
        result = load_solution(17)().letterCombinations("23")
        self.assertCountEqual(result, [a + b for a in "abc" for b in "def"])

    def test_18(self):
        result = load_solution(18)().fourSum([1, 0, -1, 0, -2, 2], 0)
        expected = [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
        self.assertCountEqual([sorted(group) for group in result], expected)

    def test_19(self):
        result = load_solution(19)().removeNthFromEnd(linked_list([1, 2, 3]), 3)
        self.assertEqual(list_values(result), [2, 3])

    def test_20(self):
        solve = load_solution(20)().isValid
        self.assertTrue(solve("{[()]}"))
        self.assertFalse(solve("([)]"))

    def test_21(self):
        result = load_solution(21)().mergeTwoLists(linked_list([1, 3, 4]), linked_list([1, 2, 4]))
        self.assertEqual(list_values(result), [1, 1, 2, 3, 4, 4])

    def test_22(self):
        result = load_solution(22)().generateParenthesis(3)
        self.assertCountEqual(result, ["((()))", "(()())", "(())()", "()(())", "()()()"])

    def test_23(self):
        lists = [linked_list([1, 4]), None, linked_list([1, 2]), linked_list([3])]
        result = load_solution(23)().mergeKLists(lists)
        self.assertEqual(list_values(result), [1, 1, 2, 3, 4])

    def test_24(self):
        result = load_solution(24)().swapPairs(linked_list([1, 2, 3, 4, 5]))
        self.assertEqual(list_values(result), [2, 1, 4, 3, 5])

    def test_25(self):
        result = load_solution(25)().reverseKGroup(linked_list([1, 2, 3, 4, 5]), 3)
        self.assertEqual(list_values(result), [3, 2, 1, 4, 5])

    def test_26(self):
        values = [0, 0, 1, 1, 1, 3]
        length = load_solution(26)().removeDuplicates(values)
        self.assertEqual(length, 3)
        self.assertEqual(values[:length], [0, 1, 3])

    def test_27(self):
        values = [3, 2, 1, 3]
        length = load_solution(27)().removeElement(values, 3)
        self.assertEqual(length, 2)
        self.assertCountEqual(values[:length], [1, 2])

    def test_28(self):
        solve = load_solution(28)().strStr
        self.assertEqual(solve("mississippi", "issip"), 4)
        self.assertEqual(solve("a", "aaa"), -1)

    def test_29(self):
        solve = load_solution(29)().divide
        self.assertEqual(solve(7, -3), -2)
        self.assertEqual(solve(-(2**31), -1), 2**31 - 1)

    def test_30(self):
        result = load_solution(30)().findSubstring("barfoofoobarfoo", ["foo", "bar", "foo"])
        self.assertCountEqual(result, [0, 3, 6])

    def test_31(self):
        values = [1, 3, 2]
        load_solution(31)().nextPermutation(values)
        self.assertEqual(values, [2, 1, 3])

    def test_32(self):
        self.assertEqual(load_solution(32)().longestValidParentheses(")()())"), 4)

    def test_33(self):
        solve = load_solution(33)().search
        self.assertEqual(solve([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(solve([3, 1], 2), -1)

    def test_34(self):
        solve = load_solution(34)().searchRange
        self.assertEqual(solve([2, 3, 3, 3, 4], 3), [1, 3])
        self.assertEqual(solve([], 3), [-1, -1])

    def test_35(self):
        self.assertEqual(load_solution(35)().searchInsert([1, 3, 5, 6], 2), 1)

    def test_36(self):
        solve = load_solution(36)().isValidSudoku
        board = [["."] * 9 for _ in range(9)]
        board[0][0] = board[3][3] = "7"
        self.assertTrue(solve(board))
        board[1][2] = "7"
        self.assertFalse(solve(board))

    def test_37(self):
        solved = [
            "534678912", "672195348", "198342567",
            "859761423", "426853791", "713924856",
            "961537284", "287419635", "345286179",
        ]
        board = [list(row) for row in solved]
        for i in range(9):
            board[i][i] = board[i][8 - i] = "."
        load_solution(37)().solveSudoku(board)
        self.assertEqual(["".join(row) for row in board], solved)

    def test_38(self):
        self.assertEqual(load_solution(38)().countAndSay(6), "312211")

    def test_39(self):
        result = load_solution(39)().combinationSum([2, 3, 6, 7], 7)
        self.assertCountEqual([sorted(group) for group in result], [[2, 2, 3], [7]])

    def test_40(self):
        result = load_solution(40)().combinationSum2([10, 1, 2, 7, 6, 1, 5], 8)
        self.assertCountEqual([sorted(group) for group in result], [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]])

    def test_41(self):
        self.assertEqual(load_solution(41)().firstMissingPositive([3, 4, -1, 1]), 2)

    def test_42(self):
        self.assertEqual(load_solution(42)().trap([4, 2, 0, 3, 2, 5]), 9)

    def test_43(self):
        solve = load_solution(43)().multiply
        self.assertEqual(solve("123", "456"), "56088")
        self.assertEqual(solve("999", "0"), "0")

    def test_44(self):
        solve = load_solution(44)().isMatch
        self.assertTrue(solve("adceb", "*a*b"))
        self.assertFalse(solve("acdcb", "a*c?b"))

    def test_45(self):
        self.assertEqual(load_solution(45)().jump([2, 3, 0, 1, 4]), 2)

    def test_46(self):
        values = [1, 2, 3]
        result = load_solution(46)().permute(values.copy())
        self.assertCountEqual([tuple(group) for group in result], permutations(values))

    def test_47(self):
        result = load_solution(47)().permuteUnique([1, 1, 2])
        self.assertCountEqual(result, [[1, 1, 2], [1, 2, 1], [2, 1, 1]])

    def test_48(self):
        matrix = [[1, 2], [3, 4]]
        load_solution(48)().rotate(matrix)
        self.assertEqual(matrix, [[3, 1], [4, 2]])

    def test_49(self):
        result = load_solution(49)().groupAnagrams(["tea", "eat", "ate", "ab", "ba", "c"])
        self.assertCountEqual([sorted(group) for group in result], [["ate", "eat", "tea"], ["ab", "ba"], ["c"]])

    def test_50(self):
        self.assertAlmostEqual(load_solution(50)().myPow(-2.0, -3), -0.125)

    def test_51(self):
        result = load_solution(51)().solveNQueens(4)
        self.assertCountEqual(result, [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ])

    def test_52(self):
        self.assertEqual(load_solution(52)().totalNQueens(5), 10)

    def test_53(self):
        solve = load_solution(53)().maxSubArray
        self.assertEqual(solve([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
        self.assertEqual(solve([-4, -2]), -2)

    def test_54(self):
        result = load_solution(54)().spiralOrder([[1, 2, 3], [4, 5, 6]])
        self.assertEqual(result, [1, 2, 3, 6, 5, 4])

    def test_55(self):
        solve = load_solution(55)().canJump
        self.assertFalse(solve([3, 2, 1, 0, 4]))
        self.assertTrue(solve([2, 0, 0]))

    def test_56(self):
        result = load_solution(56)().merge([[5, 6], [1, 3], [3, 4]])
        self.assertEqual(result, [[1, 4], [5, 6]])

    def test_57(self):
        result = load_solution(57)().insert([[1, 2], [5, 7], [9, 10]], [2, 6])
        self.assertEqual(result, [[1, 7], [9, 10]])

    def test_58(self):
        self.assertEqual(load_solution(58)().lengthOfLastWord("  test last   "), 4)

    def test_59(self):
        self.assertEqual(load_solution(59)().generateMatrix(3), [[1, 2, 3], [8, 9, 4], [7, 6, 5]])

    def test_60(self):
        self.assertEqual(load_solution(60)().getPermutation(4, 9), "2314")

    def test_61(self):
        result = load_solution(61)().rotateRight(linked_list([1, 2, 3]), 5)
        self.assertEqual(list_values(result), [2, 3, 1])

    def test_62(self):
        self.assertEqual(load_solution(62)().uniquePaths(3, 7), 28)

    def test_63(self):
        grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        self.assertEqual(load_solution(63)().uniquePathsWithObstacles(grid), 2)

    def test_64(self):
        self.assertEqual(load_solution(64)().minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)

    def test_65(self):
        solve = load_solution(65)().isNumber
        self.assertTrue(solve("-90E+3"))
        self.assertTrue(solve(".1"))
        self.assertFalse(solve("1e-"))
        self.assertFalse(solve("99e2.5"))

    def test_66(self):
        self.assertEqual(load_solution(66)().plusOne([9, 9]), [1, 0, 0])

    def test_67(self):
        self.assertEqual(load_solution(67)().addBinary("1010", "1011"), "10101")

    def test_68(self):
        result = load_solution(68)().fullJustify(["a", "bc", "d", "long", "hi"], 7)
        self.assertEqual(result, ["a  bc d", "long hi"])

    def test_69(self):
        self.assertEqual(load_solution(69)().mySqrt(2**31 - 1), 46340)

    def test_70(self):
        self.assertEqual(load_solution(70)().climbStairs(5), 8)

    def test_71(self):
        self.assertEqual(load_solution(71)().simplifyPath("/../a//b/./../c/"), "/a/c")

    def test_72(self):
        solve = load_solution(72)().minDistance
        self.assertEqual(solve("horse", "ros"), 3)
        self.assertEqual(solve("", "abc"), 3)
        self.assertEqual(solve("a" * 500, "b" * 500), 500)

    def test_73(self):
        matrix = [[0, 2, 3], [4, 5, 0], [7, 8, 9]]
        load_solution(73)().setZeroes(matrix)
        self.assertEqual(matrix, [[0, 0, 0], [0, 0, 0], [0, 8, 0]])

    def test_74(self):
        solve = load_solution(74)().searchMatrix
        self.assertTrue(solve([[1, 3], [5, 7]], 5))
        self.assertFalse(solve([[1, 3], [5, 7]], 4))

    def test_75(self):
        values = [2, 0, 2, 1, 1, 0]
        load_solution(75)().sortColors(values)
        self.assertEqual(values, [0, 0, 1, 1, 2, 2])

    def test_76(self):
        solve = load_solution(76)().minWindow
        self.assertEqual(solve("ADOBECODEBANC", "ABC"), "BANC")
        self.assertEqual(solve("aa", "aaa"), "")
        self.assertEqual(solve("abaac", "aac"), "aac")

    def test_77(self):
        result = load_solution(77)().combine(4, 2)
        self.assertCountEqual([tuple(sorted(group)) for group in result], combinations(range(1, 5), 2))

    def test_78(self):
        self.assertCountEqual(load_solution(78)().subsets([1, 2]), [[], [1], [2], [1, 2]])

    def test_79(self):
        solve = load_solution(79)().exist
        self.assertTrue(solve([list("AB"), list("DC")], "ABCD"))
        self.assertFalse(solve([list("AB"), list("DC")], "ABA"))

    def test_80(self):
        values = [1, 1, 1, 2, 2, 3]
        length = load_solution(80)().removeDuplicates(values)
        self.assertEqual(length, 5)
        self.assertEqual(values[:length], [1, 1, 2, 2, 3])

    def test_81(self):
        solve = load_solution(81)().search
        self.assertTrue(solve([1, 0, 1, 1, 1], 0))
        self.assertFalse(solve([1, 1, 1], 2))

    def test_82(self):
        result = load_solution(82)().deleteDuplicates(linked_list([1, 1, 2, 3, 3, 4]))
        self.assertEqual(list_values(result), [2, 4])

    def test_83(self):
        result = load_solution(83)().deleteDuplicates(linked_list([1, 1, 2, 3, 3, 4]))
        self.assertEqual(list_values(result), [1, 2, 3, 4])

    def test_84(self):
        self.assertEqual(load_solution(84)().largestRectangleArea([2, 1, 5, 6, 2, 3]), 10)

    def test_85(self):
        matrix = [list(row) for row in ("10100", "10111", "11111", "10010")]
        self.assertEqual(load_solution(85)().maximalRectangle(matrix), 6)

    def test_86(self):
        result = load_solution(86)().partition(linked_list([1, 4, 3, 2, 5, 2]), 3)
        self.assertEqual(list_values(result), [1, 2, 2, 4, 3, 5])

    def test_87(self):
        solve = load_solution(87)().isScramble
        self.assertTrue(solve("great", "rgeat"))
        self.assertFalse(solve("abcde", "caebd"))

    def test_88(self):
        values = [1, 2, 3, 0, 0, 0]
        load_solution(88)().merge(values, 3, [2, 5, 6], 3)
        self.assertEqual(values, [1, 2, 2, 3, 5, 6])

    def test_89(self):
        result = load_solution(89)().grayCode(3)
        self.assertEqual(result[0], 0)
        self.assertCountEqual(result, range(8))
        for a, b in zip(result, result[1:] + result[:1]):
            self.assertEqual((a ^ b).bit_count(), 1)

    def test_90(self):
        result = load_solution(90)().subsetsWithDup([1, 2, 2])
        self.assertCountEqual(result, [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]])

    def test_91(self):
        solve = load_solution(91)().numDecodings
        self.assertEqual(solve("226"), 3)
        self.assertEqual(solve("06"), 0)

    def test_92(self):
        result = load_solution(92)().reverseBetween(linked_list([1, 2, 3, 4]), 1, 3)
        self.assertEqual(list_values(result), [3, 2, 1, 4])

    def test_93(self):
        result = load_solution(93)().restoreIpAddresses("25525511135")
        self.assertCountEqual(result, ["255.255.11.135", "255.255.111.35"])

    def test_94(self):
        root = TreeNode(1, None, TreeNode(2, TreeNode(3)))
        self.assertEqual(load_solution(94)().inorderTraversal(root), [1, 3, 2])

    def test_95(self):
        roots = load_solution(95)().generateTrees(2)
        self.assertCountEqual([tree_values(root) for root in roots], [
            (1, None, (2, None, None)), (2, (1, None, None), None),
        ])

    def test_96(self):
        self.assertEqual(load_solution(96)().numTrees(4), 14)

    def test_97(self):
        solve = load_solution(97)().isInterleave
        self.assertTrue(solve("aabcc", "dbbca", "aadbbcbcac"))
        self.assertFalse(solve("aabcc", "dbbca", "aadbbbaccc"))

    def test_98(self):
        solve = load_solution(98)().isValidBST
        self.assertTrue(solve(TreeNode(2, TreeNode(1), TreeNode(3))))
        self.assertFalse(solve(TreeNode(2, TreeNode(1), TreeNode(3, TreeNode(0)))))

    def test_99(self):
        root = TreeNode(3, TreeNode(1), TreeNode(4, TreeNode(2)))
        load_solution(99)().recoverTree(root)
        self.assertEqual(tree_values(root), (2, (1, None, None), (4, (3, None, None), None)))

    def test_100(self):
        solve = load_solution(100)().isSameTree
        self.assertFalse(solve(TreeNode(1, TreeNode(2)), TreeNode(1, None, TreeNode(2))))
        self.assertTrue(solve(TreeNode(3), TreeNode(3)))
