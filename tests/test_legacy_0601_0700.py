import unittest
from collections import namedtuple

from tests.helpers import TreeNode, load_solution, tree_values


class Legacy601To700Tests(unittest.TestCase):
    def test_605(self):
        solve = load_solution(605)().canPlaceFlowers
        self.assertTrue(solve([1, 0, 0, 0, 1], 1))
        self.assertFalse(solve([1, 0, 0, 0, 1], 2))

    def test_606(self):
        root = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3))
        self.assertEqual(load_solution(606)().tree2str(root), "1(2()(4))(3)")

    def test_609(self):
        paths = ["root/a 1.txt(abc) 2.txt(def)", "root/b 3.txt(abc) 4.txt(ghi)"]
        groups = load_solution(609)().findDuplicate(paths)
        self.assertEqual([sorted(group) for group in groups], [["root/a/1.txt", "root/b/3.txt"]])

    def test_611(self):
        solve = load_solution(611)().triangleNumber
        self.assertEqual(solve([2, 2, 3, 4]), 3)
        self.assertEqual(solve([0, 1, 2, 3]), 0)

    def test_617(self):
        left = TreeNode(3, TreeNode(2))
        right = TreeNode(1, None, TreeNode(6))
        merged = load_solution(617)().mergeTrees(left, right)
        self.assertEqual(tree_values(merged), (4, (2, None, None), (6, None, None)))

    def test_621(self):
        solve = load_solution(621)().leastInterval
        self.assertEqual(solve(list("AAABBB"), 2), 8)
        self.assertEqual(solve(list("AAABBB"), 0), 6)

    def test_622(self):
        queue = load_solution(622, "MyCircularQueue")(2)
        self.assertTrue(queue.isEmpty())
        self.assertEqual(queue.Front(), -1)
        self.assertTrue(queue.enQueue(1))
        self.assertTrue(queue.enQueue(2))
        self.assertFalse(queue.enQueue(3))
        self.assertTrue(queue.deQueue())
        self.assertTrue(queue.enQueue(4))
        self.assertEqual((queue.Front(), queue.Rear()), (2, 4))

    def test_623(self):
        solve = load_solution(623)().addOneRow
        root = TreeNode(4, TreeNode(2), TreeNode(6))
        result = solve(root, 1, 2)
        self.assertEqual(tree_values(result), (4, (1, (2, None, None), None), (1, None, (6, None, None))))
        new_root = solve(root, 7, 1)
        self.assertIs(new_root.left, root)
        self.assertIsNone(new_root.right)

        # Insert above both existing grandchildren and empty positions.
        left, right = TreeNode(3), TreeNode(5)
        root = TreeNode(4, TreeNode(2, None, left), TreeNode(6, right, None))
        self.assertIs(solve(root, 8, 3), root)
        self.assertIs(root.left.right.right, left)
        self.assertIs(root.right.left.left, right)
        for parent in (root.left, root.right):
            self.assertEqual((parent.left.val, parent.right.val), (8, 8))
            self.assertIsNone(parent.left.right)
            self.assertIsNone(parent.right.left)

    def test_628(self):
        self.assertEqual(load_solution(628)().maximumProduct([-10, -8, 2, 3, 4]), 320)

    def test_630(self):
        courses = [[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]
        self.assertEqual(load_solution(630)().scheduleCourse(courses), 3)

    def test_632(self):
        solve = load_solution(632)().smallestRange
        lists = [[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]
        self.assertEqual(solve(lists), [20, 24])
        self.assertEqual(solve([[1, 3], [2, 4]]), [1, 2])

    def test_633(self):
        solve = load_solution(633)().judgeSquareSum
        self.assertTrue(solve(5))
        self.assertTrue(solve(0))
        self.assertFalse(solve(3))

    def test_636(self):
        logs = ["0:start:0", "1:start:2", "1:end:5", "0:end:6"]
        self.assertEqual(load_solution(636)().exclusiveTime(2, logs), [3, 4])

    def test_637(self):
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertEqual(load_solution(637)().averageOfLevels(root), [3.0, 14.5, 11.0])

    def test_638(self):
        solve = load_solution(638)().shoppingOffers
        self.assertEqual(solve([2, 5], [[3, 0, 5], [1, 2, 10]], [3, 2]), 14)
        self.assertEqual(solve([3], [[2, 5]], [4]), 10)

    def test_639(self):
        solve = load_solution(639)().numDecodings
        self.assertEqual(solve("**"), 96)
        self.assertEqual(solve("*0"), 2)
        self.assertEqual(solve("0*"), 0)

    def test_641(self):
        dq = load_solution(641, "MyCircularDeque")(2)
        self.assertTrue(dq.isEmpty())
        self.assertTrue(dq.insertLast(1))
        self.assertTrue(dq.insertFront(2))
        self.assertFalse(dq.insertLast(3))
        self.assertEqual((dq.getFront(), dq.getRear()), (2, 1))
        self.assertTrue(dq.deleteLast())
        self.assertTrue(dq.insertFront(3))
        self.assertEqual((dq.getFront(), dq.getRear()), (3, 2))
        self.assertTrue(dq.deleteFront())
        self.assertTrue(dq.deleteLast())
        self.assertEqual(dq.getFront(), -1)

    def test_643(self):
        self.assertAlmostEqual(load_solution(643)().findMaxAverage([1, 12, -5, -6, 50, 3], 4), 12.75)

    def test_646(self):
        self.assertEqual(load_solution(646)().findLongestChain([[1, 2], [2, 3], [3, 4]]), 2)

    def test_647(self):
        self.assertEqual(load_solution(647)().countSubstrings("aaa"), 6)

    def test_648(self):
        solve = load_solution(648)().replaceWords
        self.assertEqual(solve(["catt", "cat", "rat"], "the cattle rattled"), "the cat rat")

    def test_649(self):
        solve = load_solution(649)().predictPartyVictory
        self.assertEqual(solve("RDD"), "Dire")
        self.assertEqual(solve("RD"), "Radiant")
        self.assertEqual(solve("DRR"), "Radiant")
        self.assertEqual(solve("RDDRRD"), "Radiant")
        self.assertEqual(solve("DR" * 5000), "Dire")

    def test_650(self):
        solve = load_solution(650)().minSteps
        self.assertEqual(solve(1), 0)
        self.assertEqual(solve(12), 7)

    def test_652(self):
        a = TreeNode(2, TreeNode(4))
        b = TreeNode(3, TreeNode(2, TreeNode(4)), TreeNode(4))
        nodes = load_solution(652)().findDuplicateSubtrees(TreeNode(1, a, b))
        self.assertCountEqual([tree_values(node) for node in nodes], [(4, None, None), (2, (4, None, None), None)])

    def test_653(self):
        root = TreeNode(4, TreeNode(2), TreeNode(7))
        solve = load_solution(653)().findTarget
        self.assertTrue(solve(root, 9))
        self.assertFalse(solve(root, 8))

    def test_654(self):
        solve = load_solution(654)().constructMaximumBinaryTree
        root = solve([2, 3, 1, 0])
        self.assertEqual(tree_values(root), (3, (2, None, None), (1, None, (0, None, None))))
        root = solve([6, 3, 2, 5, 1])
        self.assertEqual(tree_values(root.right), (5, (3, None, (2, None, None)), (1, None, None)))
        for values, side, empty in ((range(1000), "left", "right"), (range(999, -1, -1), "right", "left")):
            node = solve(list(values))
            for expected in range(999, -1, -1):
                self.assertEqual(node.val, expected)
                self.assertIsNone(getattr(node, empty))
                node = getattr(node, side)
            self.assertIsNone(node)

    def test_655(self):
        actual = load_solution(655)().printTree(TreeNode(1, TreeNode(-2)))
        self.assertEqual(actual, [["", "1", ""], ["-2", "", ""]])

    def test_657(self):
        solve = load_solution(657)().judgeCircle
        self.assertTrue(solve("LRUD"))
        self.assertFalse(solve("LL"))

    def test_658(self):
        solve = load_solution(658)().findClosestElements
        self.assertEqual(solve([1, 2, 3, 4, 5], 4, 3), [1, 2, 3, 4])

    def test_659(self):
        solve = load_solution(659)().isPossible
        self.assertTrue(solve([1, 2, 3, 3, 4, 5]))
        self.assertFalse(solve([1, 2, 3, 4, 4, 5]))

    def test_661(self):
        self.assertEqual(load_solution(661)().imageSmoother([[3, 8, 4]]), [[5, 5, 6]])

    def test_662(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3, None, TreeNode(5)))
        self.assertEqual(load_solution(662)().widthOfBinaryTree(root), 4)

    def test_664(self):
        solve = load_solution(664)().strangePrinter
        self.assertEqual(solve("aba"), 2)
        self.assertEqual(solve("aaabbb"), 2)

    def test_665(self):
        solve = load_solution(665)().checkPossibility
        self.assertTrue(solve([4, 2, 3]))
        self.assertFalse(solve([3, 4, 2, 3]))

    def test_667(self):
        solve = load_solution(667)().constructArray
        for n in range(2, 9):
            for k in range(1, n):
                array = solve(n, k)
                self.assertEqual(sorted(array), list(range(1, n + 1)))
                self.assertEqual(len({abs(a - b) for a, b in zip(array, array[1:])}), k)

    def test_668(self):
        solve = load_solution(668)().findKthNumber
        for rows, columns in [(3, 3), (2, 5)]:
            values = sorted(i * j for i in range(1, rows + 1) for j in range(1, columns + 1))
            for k, expected in enumerate(values, 1):
                self.assertEqual(solve(rows, columns, k), expected)

    def test_669(self):
        root = TreeNode(3, TreeNode(0, None, TreeNode(2, TreeNode(1))), TreeNode(4))
        actual = load_solution(669)().trimBST(root, 1, 3)
        self.assertEqual(tree_values(actual), (3, (2, (1, None, None), None), None))

    def test_670(self):
        solve = load_solution(670)().maximumSwap
        self.assertEqual(solve(1993), 9913)
        self.assertEqual(solve(9973), 9973)

    def test_671(self):
        solve = load_solution(671)().findSecondMinimumValue
        self.assertEqual(solve(TreeNode(2, TreeNode(2), TreeNode(4))), 4)
        self.assertEqual(solve(TreeNode(2, TreeNode(2), TreeNode(2))), -1)

    def test_673(self):
        solve = load_solution(673)().findNumberOfLIS
        self.assertEqual(solve([1, 3, 5, 4, 7]), 2)
        self.assertEqual(solve([2, 2, 2]), 3)

    def test_674(self):
        self.assertEqual(load_solution(674)().findLengthOfLCIS([1, 3, 5, 4, 7]), 3)

    def test_675(self):
        solve = load_solution(675)().cutOffTree
        self.assertEqual(solve([[1, 2, 3], [0, 0, 4], [7, 6, 5]]), 6)
        self.assertEqual(solve([[0, 2], [3, 4]]), -1)
        self.assertEqual(solve([[1, 0, 2]]), -1)

    def test_676(self):
        dictionary = load_solution(676, "MagicDictionary")()
        dictionary.buildDict(["hello", "kite"])
        self.assertTrue(dictionary.search("hallo"))
        self.assertFalse(dictionary.search("hello"))
        self.assertFalse(dictionary.search("kit"))

    def test_677(self):
        mapping = load_solution(677, "MapSum")()
        mapping.insert("apple", 3)
        mapping.insert("app", 2)
        self.assertEqual(mapping.sum("ap"), 5)
        mapping.insert("apple", 1)
        self.assertEqual(mapping.sum("ap"), 3)
        self.assertEqual(mapping.sum("b"), 0)

    def test_678(self):
        solve = load_solution(678)().checkValidString
        self.assertTrue(solve("(*))"))
        self.assertFalse(solve(")*("))

    def test_680(self):
        solve = load_solution(680)().validPalindrome
        self.assertTrue(solve("abca"))
        self.assertFalse(solve("abc"))

    def test_682(self):
        self.assertEqual(load_solution(682)().calPoints(["5", "2", "C", "D", "+"]), 30)

    def test_684(self):
        edges = [[1, 2], [1, 3], [2, 3]]
        self.assertEqual(load_solution(684)().findRedundantConnection(edges), [2, 3])

    def test_686(self):
        solve = load_solution(686)().repeatedStringMatch
        self.assertEqual(solve("abcd", "cdabcdab"), 3)
        self.assertEqual(solve("abc", "ac"), -1)

    def test_687(self):
        root = TreeNode(1, TreeNode(1, TreeNode(1)), TreeNode(1, None, TreeNode(2)))
        self.assertEqual(load_solution(687)().longestUnivaluePath(root), 3)

    def test_688(self):
        self.assertAlmostEqual(load_solution(688)().knightProbability(3, 2, 0, 0), 0.0625)

    def test_690(self):
        employee = namedtuple("Employee", "id importance subordinates")
        staff = [employee(7, 4, [9, 2]), employee(2, -1, []), employee(9, 2, [3]), employee(3, 7, [])]
        self.assertEqual(load_solution(690)().getImportance(staff, 7), 12)

    def test_692(self):
        solve = load_solution(692)().topKFrequent
        self.assertEqual(solve(["z", "a", "b", "z", "a"], 2), ["a", "z"])

    def test_693(self):
        solve = load_solution(693)().hasAlternatingBits
        self.assertTrue(solve(10))
        self.assertFalse(solve(11))

    def test_695(self):
        solve = load_solution(695)().maxAreaOfIsland
        self.assertEqual(solve([[1, 0], [0, 1]]), 1)
        self.assertEqual(solve([[1] * 50 for _ in range(50)]), 2500)

    def test_696(self):
        self.assertEqual(load_solution(696)().countBinarySubstrings("00110011"), 6)

    def test_699(self):
        solve = load_solution(699)().fallingSquares
        self.assertEqual(solve([[1, 2], [2, 3], [6, 1]]), [2, 5, 5])
        self.assertEqual(solve([[1, 2], [3, 2]]), [2, 2])

    def test_700(self):
        root = TreeNode(4, TreeNode(2, TreeNode(1)), TreeNode(7))
        solve = load_solution(700)().searchBST
        self.assertIs(solve(root, 2), root.left)
        self.assertIsNone(solve(root, 5))
