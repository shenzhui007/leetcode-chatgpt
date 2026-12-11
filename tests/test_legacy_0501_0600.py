import unittest
from collections import namedtuple
from unittest.mock import patch

from tests.helpers import TreeNode, load_solution, tree_values


QuadNode = namedtuple("QuadNode", "val isLeaf topLeft topRight bottomLeft bottomRight", defaults=[None] * 4)
NaryNode = namedtuple("NaryNode", "val children", defaults=[()])


def nary_tree():
    return NaryNode(1, [NaryNode(2, [NaryNode(4)]), NaryNode(3)])


class Legacy501To600Tests(unittest.TestCase):
    def test_501(self):
        root = TreeNode(2, TreeNode(1), TreeNode(2))
        self.assertEqual(load_solution(501)().findMode(root), [2])

    def test_502(self):
        solve = load_solution(502)().findMaximizedCapital
        self.assertEqual(solve(2, 0, [1, 2, 3], [0, 1, 1]), 4)
        self.assertEqual(solve(3, 1, [9], [2]), 1)

    def test_503(self):
        self.assertEqual(load_solution(503)().nextGreaterElements([1, 2, 1]), [2, -1, 2])

    def test_504(self):
        solve = load_solution(504)().convertToBase7
        self.assertEqual(solve(-8), "-11")
        self.assertEqual(solve(0), "0")

    def test_506(self):
        ranks = load_solution(506)().findRelativeRanks([9, 4, 10, 8])
        self.assertEqual(ranks, ["Silver Medal", "4", "Gold Medal", "Bronze Medal"])

    def test_507(self):
        solve = load_solution(507)().checkPerfectNumber
        self.assertTrue(solve(28))
        self.assertFalse(solve(1))

    def test_508(self):
        root = TreeNode(5, TreeNode(2), TreeNode(-5))
        self.assertEqual(load_solution(508)().findFrequentTreeSum(root), [2])

    def test_509(self):
        self.assertEqual(load_solution(509)().fib(10), 55)

    def test_513(self):
        root = TreeNode(2, TreeNode(1), TreeNode(3, TreeNode(4), TreeNode(5)))
        self.assertEqual(load_solution(513)().findBottomLeftValue(root), 4)

    def test_514(self):
        self.assertEqual(load_solution(514)().findRotateSteps("godding", "gd"), 4)

    def test_515(self):
        root = TreeNode(-1, TreeNode(-4), TreeNode(-2))
        self.assertEqual(load_solution(515)().largestValues(root), [-1, -2])

    def test_516(self):
        self.assertEqual(load_solution(516)().longestPalindromeSubseq("bbbab"), 4)

    def test_517(self):
        solve = load_solution(517)().findMinMoves
        self.assertEqual(solve([1, 0, 5]), 3)
        self.assertEqual(solve([0, 2, 0]), -1)

    def test_518(self):
        solve = load_solution(518)().change
        self.assertEqual(solve(5, [1, 2, 5]), 4)
        self.assertEqual(solve(0, [2]), 1)

    def test_520(self):
        solve = load_solution(520)().detectCapitalUse
        self.assertTrue(solve("London"))
        self.assertFalse(solve("FlaG"))

    def test_521(self):
        solve = load_solution(521)().findLUSlength
        self.assertEqual(solve("aba", "abc"), 3)
        self.assertEqual(solve("abc", "abc"), -1)

    def test_522(self):
        solve = load_solution(522)().findLUSlength
        self.assertEqual(solve(["aaa", "aaa", "aa", "ab"]), 2)
        self.assertEqual(solve(["abc", "abc", "ac"]), -1)

    def test_523(self):
        solve = load_solution(523)().checkSubarraySum
        self.assertTrue(solve([23, 2, 4, 6, 7], 6))
        self.assertFalse(solve([1, 6], 6))

    def test_524(self):
        solve = load_solution(524)().findLongestWord
        self.assertEqual(solve("abpcplea", ["ale", "apple", "monkey", "plea"]), "apple")
        self.assertEqual(solve("abc", ["ac", "ab"]), "ab")

    def test_525(self):
        self.assertEqual(load_solution(525)().findMaxLength([0, 1, 0, 0, 1]), 4)

    def test_526(self):
        self.assertEqual(load_solution(526)().countArrangement(4), 8)

    def test_528(self):
        picker = load_solution(528)([1, 2, 1])
        with patch("random.random", side_effect=[0.0, 0.25, 0.5, 0.75, 0.99]):
            self.assertEqual([picker.pickIndex() for _ in range(5)], [0, 1, 1, 2, 2])

    def test_529(self):
        solve = load_solution(529)().updateBoard
        self.assertEqual(solve([list("EEM")], [0, 0]), [list("B1M")])
        self.assertEqual(solve([["M"]], [0, 0]), [["X"]])
        self.assertEqual(solve([["E"] * 50 for _ in range(50)], [0, 0]), [["B"] * 50] * 50)

    def test_530(self):
        root = TreeNode(8, TreeNode(3, None, TreeNode(7)), TreeNode(12))
        self.assertEqual(load_solution(530)().getMinimumDifference(root), 1)

    def test_532(self):
        solve = load_solution(532)().findPairs
        self.assertEqual(solve([3, 1, 4, 1, 5], 2), 2)
        self.assertEqual(solve([2, 2, 2, 1], 0), 1)

    def test_535(self):
        codec = load_solution(535, "Codec")()
        first, second = "https://example.org/a", "https://example.org/b"
        with patch("random.choice", side_effect="a" * 12 + "b" * 6):
            key1 = codec.encode(first)
            key2 = codec.encode(second)
        self.assertNotEqual(key1, key2)
        self.assertEqual(codec.decode(key1), first)
        self.assertEqual(codec.decode(key2), second)

    def test_537(self):
        self.assertEqual(load_solution(537)().complexNumberMultiply("1+-1i", "1+-1i"), "0+-2i")

    def test_538(self):
        root = TreeNode(2, TreeNode(1), TreeNode(3))
        result = load_solution(538)().convertBST(root)
        self.assertEqual(tree_values(result), (5, (6, None, None), (3, None, None)))

    def test_539(self):
        solve = load_solution(539)().findMinDifference
        self.assertEqual(solve(["00:00", "12:42", "23:59"]), 1)
        self.assertEqual(solve(["12:12", "12:12"]), 0)

    def test_540(self):
        self.assertEqual(load_solution(540)().singleNonDuplicate([1, 1, 3, 5, 5]), 3)

    def test_541(self):
        self.assertEqual(load_solution(541)().reverseStr("abcdefg", 2), "bacdfeg")

    def test_542(self):
        self.assertEqual(load_solution(542)().updateMatrix([[1, 1, 1], [1, 0, 1]]), [[2, 1, 2], [1, 0, 1]])

    def test_543(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
        self.assertEqual(load_solution(543)().diameterOfBinaryTree(root), 3)

    def test_546(self):
        self.assertEqual(load_solution(546)().removeBoxes([1, 3, 2, 2, 2, 3, 4, 3, 1]), 23)

    def test_547(self):
        matrix = [[1, 1, 0], [1, 1, 0], [0, 0, 1]]
        self.assertEqual(load_solution(547)().findCircleNum(matrix), 2)

    def test_551(self):
        solve = load_solution(551)().checkRecord
        self.assertTrue(solve("PPALLP"))
        self.assertFalse(solve("PPALLL"))
        self.assertFalse(solve("APA"))

    def test_553(self):
        solve = load_solution(553)().optimalDivision
        self.assertEqual(solve([1000, 100, 10, 2]), "1000/(100/10/2)")
        self.assertEqual(solve([2, 3]), "2/3")

    def test_554(self):
        wall = [[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]
        self.assertEqual(load_solution(554)().leastBricks(wall), 2)

    def test_556(self):
        solve = load_solution(556)().nextGreaterElement
        self.assertEqual(solve(12431), 13124)
        self.assertEqual(solve(2147483647), -1)

    def test_557(self):
        self.assertEqual(load_solution(557)().reverseWords("Hello world"), "olleH dlrow")

    def test_558(self):
        solve = load_solution(558, Node=QuadNode)().intersect
        zero, one = QuadNode(False, True), QuadNode(True, True)
        tree1 = QuadNode(False, False, one, zero, one, zero)
        tree2 = QuadNode(False, False, zero, one, zero, one)
        self.assertEqual(solve(tree1, tree2), one)
        self.assertEqual(solve(zero, tree1), tree1)

    def test_559(self):
        self.assertEqual(load_solution(559)().maxDepth(nary_tree()), 3)

    def test_560(self):
        solve = load_solution(560)().subarraySum
        self.assertEqual(solve([1, -1, 1, -1], 0), 4)
        self.assertEqual(solve([0, 0, 0], 0), 6)

    def test_561(self):
        self.assertEqual(load_solution(561)().arrayPairSum([1, 4, 3, 2]), 4)

    def test_563(self):
        root = TreeNode(4, TreeNode(2, TreeNode(3), TreeNode(5)), TreeNode(9, None, TreeNode(7)))
        self.assertEqual(load_solution(563)().findTilt(root), 15)

    def test_565(self):
        self.assertEqual(load_solution(565)().arrayNesting([5, 4, 0, 3, 1, 6, 2]), 4)

    def test_566(self):
        solve = load_solution(566)().matrixReshape
        self.assertEqual(solve([[1, 2], [3, 4]], 1, 4), [[1, 2, 3, 4]])
        self.assertEqual(solve([[1, 2]], 2, 2), [[1, 2]])

    def test_567(self):
        solve = load_solution(567)().checkInclusion
        self.assertTrue(solve("ab", "eidbaooo"))
        self.assertFalse(solve("ab", "eidboaoo"))

    def test_572(self):
        solve = load_solution(572)().isSubtree
        root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
        self.assertTrue(solve(root, TreeNode(4, TreeNode(1), TreeNode(2))))
        self.assertFalse(solve(root, TreeNode(4, TreeNode(1))))

    def test_575(self):
        self.assertEqual(load_solution(575)().distributeCandies([1, 1, 1, 1, 2, 2]), 2)

    def test_576(self):
        self.assertEqual(load_solution(576)().findPaths(2, 2, 2, 0, 0), 6)

    def test_581(self):
        solve = load_solution(581)().findUnsortedSubarray
        self.assertEqual(solve([2, 6, 4, 8, 10, 9, 15]), 5)
        self.assertEqual(solve([1, 1, 2]), 0)

    def test_583(self):
        self.assertEqual(load_solution(583)().minDistance("sea", "eat"), 2)

    def test_589(self):
        self.assertEqual(load_solution(589)().preorder(nary_tree()), [1, 2, 4, 3])

    def test_590(self):
        self.assertEqual(load_solution(590)().postorder(nary_tree()), [4, 2, 3, 1])

    def test_593(self):
        solve = load_solution(593)().validSquare
        self.assertTrue(solve([0, 1], [2, 1], [1, 0], [1, 2]))
        self.assertFalse(solve([0, 0], [0, 1], [2, 0], [2, 1]))

    def test_594(self):
        self.assertEqual(load_solution(594)().findLHS([1, 3, 2, 2, 5, 2, 3, 7]), 5)

    def test_598(self):
        solve = load_solution(598)().maxCount
        self.assertEqual(solve(4, 5, [[2, 4], [3, 3]]), 6)
        self.assertEqual(solve(4, 5, []), 20)

    def test_599(self):
        result = load_solution(599)().findRestaurant(["tea", "rice", "corn"], ["rice", "tea", "corn"])
        self.assertCountEqual(result, ["tea", "rice"])
