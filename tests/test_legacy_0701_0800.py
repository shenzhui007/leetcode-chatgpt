import unittest
from itertools import product

from tests.helpers import TreeNode, linked_list, list_values, load_solution


class Legacy701To800Tests(unittest.TestCase):
    def test_701(self):
        root = TreeNode(4, TreeNode(2), TreeNode(7))
        result = load_solution(701)().insertIntoBST(root, 5)

        def inorder(node):
            return inorder(node.left) + [node.val] + inorder(node.right) if node else []

        self.assertEqual(inorder(result), [2, 4, 5, 7])

    def test_703(self):
        stream = load_solution(703, "KthLargest")(3, [4, 5, 8, 2])
        self.assertEqual([stream.add(n) for n in [3, 5, 10, 9, 4]], [4, 5, 5, 8, 8])

    def test_704(self):
        solve = load_solution(704)().search
        self.assertEqual(solve([-4, 1, 5, 12], 12), 3)
        self.assertEqual(solve([-4, 1, 5, 12], 2), -1)

    def test_705(self):
        numbers = load_solution(705, "MyHashSet")()
        numbers.add(0)
        numbers.add(1_000_000)
        numbers.add(0)
        self.assertTrue(numbers.contains(0))
        numbers.remove(0)
        numbers.remove(1)
        self.assertFalse(numbers.contains(0))
        self.assertTrue(numbers.contains(1_000_000))

    def test_707(self):
        items = load_solution(707, "MyLinkedList")()
        items.addAtHead(1)
        items.addAtTail(3)
        items.addAtIndex(1, 2)
        self.assertEqual([items.get(i) for i in range(3)], [1, 2, 3])
        items.deleteAtIndex(1)
        self.assertEqual(items.get(1), 3)
        self.assertEqual(items.get(2), -1)

    def test_709(self):
        self.assertEqual(load_solution(709)().toLowerCase("HeLLo-42"), "hello-42")

    def test_712(self):
        self.assertEqual(load_solution(712)().minimumDeleteSum("sea", "eat"), 231)

    def test_713(self):
        solve = load_solution(713)().numSubarrayProductLessThanK
        self.assertEqual(solve([10, 5, 2, 6], 100), 8)
        self.assertEqual(solve([1, 1, 1], 1), 0)

    def test_714(self):
        self.assertEqual(load_solution(714)().maxProfit([1, 3, 2, 8, 4, 9], 2), 8)

    def test_717(self):
        solve = load_solution(717)().isOneBitCharacter
        self.assertTrue(solve([1, 0, 0]))
        self.assertFalse(solve([1, 1, 1, 0]))

    def test_718(self):
        self.assertEqual(load_solution(718)().findLength([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]), 3)

    def test_719(self):
        solve = load_solution(719)().smallestDistancePair
        nums = [1, 9, 3, 1, 4]
        distances = sorted(abs(a - b) for i, a in enumerate(nums) for b in nums[i + 1:])
        for k, expected in enumerate(distances, 1):
            self.assertEqual(solve(nums.copy(), k), expected)

    def test_720(self):
        words = ["a", "ap", "app", "appl", "apply", "apple", "applesauce"]
        self.assertEqual(load_solution(720)().longestWord(words), "apple")

    def test_722(self):
        source = ["a/*comment", "middle", "*/b", "// skip", "c// skip"]
        self.assertEqual(load_solution(722)().removeComments(source), ["ab", "c"])

    def test_724(self):
        solve = load_solution(724)().pivotIndex
        self.assertEqual(solve([1, 7, 3, 6, 5, 6]), 3)
        self.assertEqual(solve([0, 0]), 0)
        self.assertEqual(solve([1, 2]), -1)

    def test_725(self):
        solve = load_solution(725)().splitListToParts
        parts = solve(linked_list([1, 2, 3, 4, 5]), 3)
        self.assertEqual([list_values(part) for part in parts], [[1, 2], [3, 4], [5]])
        self.assertEqual([list_values(part) for part in solve(linked_list([1]), 3)], [[1], [], []])

    def test_726(self):
        self.assertEqual(load_solution(726)().countOfAtoms("K4(ON(SO3)2)2"), "K4N2O14S4")

    def test_728(self):
        solve = load_solution(728)().selfDividingNumbers
        self.assertEqual(solve(9, 22), [9, 11, 12, 15, 22])

    def test_729(self):
        calendar = load_solution(729, "MyCalendar")()
        self.assertTrue(calendar.book(10, 20))
        self.assertFalse(calendar.book(15, 25))
        self.assertTrue(calendar.book(20, 30))

    def test_730(self):
        solve = load_solution(730)().countPalindromicSubsequences
        self.assertEqual(solve("bccb"), 6)
        self.assertEqual(solve("aaaaa"), 5)

    def test_731(self):
        calendar = load_solution(731, "MyCalendarTwo")()
        intervals = [(10, 20), (50, 60), (10, 40), (5, 15), (5, 10), (25, 55)]
        self.assertEqual([calendar.book(a, b) for a, b in intervals], [True, True, True, False, True, True])

    def test_732(self):
        calendar = load_solution(732, "MyCalendarThree")()
        intervals = [(10, 20), (50, 60), (10, 40), (5, 15), (5, 10), (25, 55)]
        self.assertEqual([calendar.book(a, b) for a, b in intervals], [1, 1, 2, 3, 3, 3])

    def test_733(self):
        solve = load_solution(733)().floodFill
        self.assertEqual(solve([[1, 0], [0, 1]], 0, 0, 2), [[2, 0], [0, 1]])
        self.assertEqual(solve([[1] * 50 for _ in range(50)], 0, 0, 2), [[2] * 50] * 50)
        self.assertEqual(solve([[4]], 0, 0, 4), [[4]])

    def test_735(self):
        solve = load_solution(735)().asteroidCollision
        self.assertEqual(solve([10, 2, -5]), [10])
        self.assertEqual(solve([-3, 2, -2, 4]), [-3, 4])

    def test_738(self):
        solve = load_solution(738)().monotoneIncreasingDigits
        self.assertEqual(solve(332), 299)
        self.assertEqual(solve(1234), 1234)

    def test_739(self):
        solve = load_solution(739)().dailyTemperatures
        self.assertEqual(solve([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0])

    def test_740(self):
        self.assertEqual(load_solution(740)().deleteAndEarn([2, 2, 3, 3, 3, 4]), 9)

    def test_743(self):
        solve = load_solution(743)().networkDelayTime
        self.assertEqual(solve([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2)
        self.assertEqual(solve([[1, 2, 1]], 2, 2), -1)

    def test_744(self):
        solve = load_solution(744)().nextGreatestLetter
        self.assertEqual(solve(["c", "f", "j"], "c"), "f")
        self.assertEqual(solve(["c", "f", "j"], "z"), "c")

    def test_745(self):
        words = load_solution(745, "WordFilter")(["apple", "ample", "apply", "apple"])
        self.assertEqual(words.f("ap", "le"), 3)
        self.assertEqual(words.f("am", "le"), 1)
        self.assertEqual(words.f("am", "ly"), -1)

    def test_746(self):
        self.assertEqual(load_solution(746)().minCostClimbingStairs([10, 15, 20]), 15)

    def test_747(self):
        solve = load_solution(747)().dominantIndex
        self.assertEqual(solve([3, 6, 1, 0]), 1)
        self.assertEqual(solve([1, 2, 3, 4]), -1)

    def test_748(self):
        solve = load_solution(748)().shortestCompletingWord
        self.assertEqual(solve("1s3 PSt", ["step", "steps", "stripe", "stepple"]), "steps")

    def test_752(self):
        solve = load_solution(752)().openLock
        self.assertEqual(solve(["0201", "0101", "0102", "1212", "2002"], "0202"), 6)
        self.assertEqual(solve(["0000"], "8888"), -1)

    def test_754(self):
        solve = load_solution(754)().reachNumber
        self.assertEqual(solve(-2), 3)
        self.assertEqual(solve(3), 2)

    def test_761(self):
        self.assertEqual(load_solution(761)().makeLargestSpecial("11011000"), "11100100")

    def test_762(self):
        self.assertEqual(load_solution(762)().countPrimeSetBits(6, 10), 4)

    def test_763(self):
        self.assertEqual(load_solution(763)().partitionLabels("ababcbacadefegdehijhklij"), [9, 7, 8])

    def test_765(self):
        solve = load_solution(765)().minSwapsCouples
        self.assertEqual(solve([0, 2, 1, 4, 3, 5]), 2)
        self.assertEqual(solve([3, 2, 0, 1]), 0)

    def test_766(self):
        solve = load_solution(766)().isToeplitzMatrix
        self.assertTrue(solve([[1, 2, 3], [4, 1, 2]]))
        self.assertFalse(solve([[1, 2], [2, 2]]))

    def test_767(self):
        solve = load_solution(767)().reorganizeString
        self.assertEqual(solve("aaab"), "")
        for original in ["aab", "aaabbcc", "aabbccdd"]:
            result = solve(original)
            self.assertCountEqual(result, original)
            self.assertTrue(all(a != b for a, b in zip(result, result[1:])))

    def test_769(self):
        solve = load_solution(769)().maxChunksToSorted
        self.assertEqual(solve([1, 0, 2, 3, 4]), 4)
        self.assertEqual(solve([4, 3, 2, 1, 0]), 1)

    def test_771(self):
        self.assertEqual(load_solution(771)().numJewelsInStones("aA", "aAAbbbb"), 3)

    def test_773(self):
        solve = load_solution(773)().slidingPuzzle
        self.assertEqual(solve([[1, 2, 3], [4, 0, 5]]), 1)
        self.assertEqual(solve([[1, 2, 3], [5, 4, 0]]), -1)

    def test_775(self):
        solve = load_solution(775)().isIdealPermutation
        self.assertTrue(solve([1, 0, 2]))
        self.assertFalse(solve([1, 2, 0]))

    def test_778(self):
        solve = load_solution(778)().swimInWater
        self.assertEqual(solve([[0, 2], [1, 3]]), 3)
        grid = [[row * 50 + col for col in range(50)] for row in range(50)]
        self.assertEqual(solve(grid), 2499)

    def test_779(self):
        solve = load_solution(779)().kthGrammar
        self.assertEqual([solve(4, i) for i in range(1, 9)], [0, 1, 1, 0, 1, 0, 0, 1])

    def test_780(self):
        solve = load_solution(780)().reachingPoints
        self.assertTrue(solve(1, 1, 3, 5))
        self.assertFalse(solve(1, 1, 2, 2))
        self.assertTrue(solve(2, 3, 2, 999999999))

    def test_781(self):
        solve = load_solution(781)().numRabbits
        self.assertEqual(solve([1, 1, 2]), 5)
        self.assertEqual(solve([0, 0, 1, 1, 1]), 6)

    def test_783(self):
        root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6))
        self.assertEqual(load_solution(783)().minDiffInBST(root), 1)

    def test_784(self):
        result = load_solution(784)().letterCasePermutation("a1b2")
        self.assertCountEqual(result, ["a1b2", "a1B2", "A1b2", "A1B2"])

    def test_785(self):
        solve = load_solution(785)().isBipartite
        self.assertTrue(solve([[1, 3], [0, 2], [1, 3], [0, 2]]))
        self.assertFalse(solve([[], [2, 3], [1, 3], [1, 2]]))

    def test_787(self):
        solve = load_solution(787)().findCheapestPrice
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
        self.assertEqual(solve(3, flights, 0, 2, 0), 500)
        self.assertEqual(solve(3, flights, 0, 2, 1), 200)
        self.assertEqual(solve(3, flights, 2, 0, 1), -1)

    def test_788(self):
        self.assertEqual(load_solution(788)().rotatedDigits(10), 4)

    def test_789(self):
        solve = load_solution(789)().escapeGhosts
        self.assertTrue(solve([[1, 0], [0, 3]], [0, 1]))
        self.assertFalse(solve([[2, 0]], [1, 0]))

    def test_790(self):
        solve = load_solution(790)().numTilings
        self.assertEqual([solve(i) for i in range(1, 6)], [1, 2, 5, 11, 24])

    def test_791(self):
        self.assertEqual(load_solution(791)().customSortString("cba", "abbcc"), "ccbba")

    def test_793(self):
        solve = load_solution(793)().preimageSizeFZF
        self.assertEqual(solve(0), 5)
        self.assertEqual(solve(5), 0)
        self.assertEqual(solve(6), 5)

    def test_794(self):
        solve = load_solution(794)().validTicTacToe
        self.assertTrue(solve(["XOX", "O O", "XOX"]))
        self.assertFalse(solve(["XXX", "OOO", "   "]))
        self.assertFalse(solve(["O  ", "   ", "   "]))

    def test_795(self):
        self.assertEqual(load_solution(795)().numSubarrayBoundedMax([2, 1, 4, 3], 2, 3), 3)

    def test_796(self):
        solve = load_solution(796)().rotateString
        self.assertTrue(solve("abcde", "cdeab"))
        self.assertFalse(solve("abcde", "abced"))

    def test_797(self):
        paths = load_solution(797)().allPathsSourceTarget([[1, 2], [3], [3], []])
        self.assertCountEqual(paths, [[0, 1, 3], [0, 2, 3]])

    def test_798(self):
        solve = load_solution(798)().bestRotation
        for values in product(range(4), repeat=4):
            scores = [sum(v <= i for i, v in enumerate(values[k:] + values[:k])) for k in range(4)]
            self.assertEqual(solve(values), scores.index(max(scores)))

    def test_799(self):
        solve = load_solution(799)().champagneTower
        self.assertAlmostEqual(solve(4, 2, 0), 0.25)
        self.assertAlmostEqual(solve(4, 2, 1), 0.5)
