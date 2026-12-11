from itertools import product
import unittest

from tests.helpers import TreeNode, linked_list, list_values, load_solution


class NestedInteger:
    def __init__(self, value=None):
        self.value = value
        self.items = [] if value is None else None

    def isInteger(self):
        return self.value is not None

    def getInteger(self):
        return self.value

    def getList(self):
        return self.items

    def add(self, item):
        self.items.append(item)


class Legacy301To400Tests(unittest.TestCase):
    def test_301(self):
        solve = load_solution(301)().removeInvalidParentheses
        self.assertCountEqual(solve('(a)())()'), ['(a)()()', '(a())()'])
        self.assertEqual(solve(')('), [''])

    def test_303(self):
        array = load_solution(303, 'NumArray')([-2, 0, 3, -5, 2, -1])
        self.assertEqual(array.sumRange(0, 2), 1)
        self.assertEqual(array.sumRange(2, 5), -1)

    def test_304(self):
        matrix = load_solution(304, 'NumMatrix')([[1, 2, 3], [4, 5, 6]])
        self.assertEqual(matrix.sumRegion(0, 1, 1, 2), 16)
        self.assertEqual(matrix.sumRegion(1, 0, 1, 0), 4)

    def test_306(self):
        solve = load_solution(306)().isAdditiveNumber
        self.assertTrue(solve('199100199'))
        self.assertTrue(solve('000'))
        self.assertFalse(solve('1023'))

    def test_307(self):
        array = load_solution(307, 'NumArray')([1, 3, 5])
        self.assertEqual(array.sumRange(0, 2), 9)
        array.update(1, -1)
        self.assertEqual(array.sumRange(1, 2), 4)

    def test_309(self):
        self.assertEqual(load_solution(309)().maxProfit([1, 2, 3, 0, 2]), 3)

    def test_310(self):
        solve = load_solution(310)().findMinHeightTrees
        self.assertCountEqual(solve(4, [[0, 1], [1, 2], [2, 3]]), [1, 2])
        self.assertEqual(solve(1, []), [0])
        self.assertEqual(solve(9, [[i, i + 1] for i in range(8)]), [4])
        star = [[0, leaf] for leaf in range(19_999, 0, -1)]
        self.assertEqual(solve(20_000, star), [0])

    def test_312(self):
        self.assertEqual(load_solution(312)().maxCoins([3, 1, 5, 8]), 167)

    def test_313(self):
        solve = load_solution(313)().nthSuperUglyNumber
        self.assertEqual(solve(12, [2, 7, 13, 19]), 32)
        self.assertEqual(solve(1, [5]), 1)

    def test_315(self):
        solve = load_solution(315)().countSmaller
        for values in product((-1, 0, 2), repeat=5):
            expected = [sum(y < x for y in values[i + 1:]) for i, x in enumerate(values)]
            self.assertEqual(solve(list(values)), expected)
        self.assertEqual(solve([5, 2, 6, 1]), [2, 1, 1, 0])

    def test_316(self):
        self.assertEqual(load_solution(316)().removeDuplicateLetters('cbacdcbc'), 'acdb')

    def test_318(self):
        solve = load_solution(318)().maxProduct
        self.assertEqual(solve(['abcw', 'baz', 'foo', 'bar', 'xtfn', 'abcdef']), 16)
        self.assertEqual(solve(['aa', 'ab', 'ac']), 0)

    def test_319(self):
        solve = load_solution(319)().bulbSwitch
        self.assertEqual(solve(15), 3)
        self.assertEqual(solve(16), 4)

    def test_321(self):
        solve = load_solution(321)().maxNumber
        self.assertEqual(solve([3, 4, 6, 5], [9, 1, 2, 5, 8, 3], 5), [9, 8, 6, 5, 3])
        self.assertEqual(solve([6, 7], [6, 0, 4], 5), [6, 7, 6, 0, 4])

    def test_322(self):
        solve = load_solution(322)().coinChange
        self.assertEqual(solve([1, 2, 5], 11), 3)
        self.assertEqual(solve([2], 3), -1)
        self.assertEqual(solve([2], 0), 0)

    def test_324(self):
        solve = load_solution(324)().wiggleSort
        for nums in [[1, 5, 1, 1, 6, 4], [1, 3, 2, 2, 3]]:
            original = sorted(nums)
            solve(nums)
            self.assertEqual(sorted(nums), original)
            for i in range(1, len(nums)):
                if i % 2:
                    self.assertLess(nums[i - 1], nums[i])
                else:
                    self.assertGreater(nums[i - 1], nums[i])

    def test_326(self):
        solve = load_solution(326)().isPowerOfThree
        self.assertTrue(solve(3**19))
        self.assertFalse(solve(45))
        self.assertFalse(solve(0))

    def test_327(self):
        solve = load_solution(327)().countRangeSum
        self.assertEqual(solve([-2, 5, -1], -2, 2), 3)
        self.assertEqual(solve([0, 0, 0], 0, 0), 6)

    def test_328(self):
        result = load_solution(328)().oddEvenList(linked_list([1, 2, 3, 4, 5]))
        self.assertEqual(list_values(result), [1, 3, 5, 2, 4])

    def test_329(self):
        solve = load_solution(329)().longestIncreasingPath
        self.assertEqual(solve([[9, 9, 4], [6, 6, 8], [2, 1, 1]]), 4)
        # A continuous winding path exceeds Python's default recursion depth.
        matrix = []
        for row in range(40):
            values = list(range(row * 40, (row + 1) * 40))
            matrix.append(values if row % 2 == 0 else values[::-1])
        self.assertEqual(solve(matrix), 1600)

    def test_330(self):
        solve = load_solution(330)().minPatches
        self.assertEqual(solve([1, 5, 10], 20), 2)
        self.assertEqual(solve([], 7), 3)

    def test_331(self):
        solve = load_solution(331)().isValidSerialization
        self.assertTrue(solve('9,3,4,#,#,1,#,#,2,#,6,#,#'))
        self.assertFalse(solve('9,#,#,1'))

    def test_332(self):
        solve = load_solution(332)().findItinerary
        tickets = [['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']]
        self.assertEqual(solve(tickets), ['JFK', 'NRT', 'JFK', 'KUL'])
        # Preserve duplicate tickets and prefer ATL whenever both tours are possible.
        tickets = [['JFK', 'SFO'], ['SFO', 'JFK'], ['JFK', 'ATL'], ['ATL', 'JFK']] * 75
        self.assertEqual(solve(tickets), ['JFK'] + ['ATL', 'JFK'] * 75 + ['SFO', 'JFK'] * 75)

    def test_334(self):
        solve = load_solution(334)().increasingTriplet
        self.assertTrue(solve([2, 1, 5, 0, 4, 6]))
        self.assertFalse(solve([2, 2, 3]))

    def test_335(self):
        solve = load_solution(335)().isSelfCrossing
        self.assertTrue(solve([2, 1, 1, 2]))
        self.assertFalse(solve([1, 2, 3, 4]))

    def test_336(self):
        solve = load_solution(336)().palindromePairs
        for words in [['abcd', 'dcba', 'lls', 's', 'sssll'], ['a', '', 'aba', 'ab']]:
            expected = [[i, j] for i, a in enumerate(words) for j, b in enumerate(words)
                        if i != j and a + b == (a + b)[::-1]]
            self.assertCountEqual(solve(words), expected)

    def test_337(self):
        root = TreeNode(3, TreeNode(2, None, TreeNode(3)), TreeNode(3, None, TreeNode(1)))
        self.assertEqual(load_solution(337)().rob(root), 7)

    def test_338(self):
        self.assertEqual(load_solution(338)().countBits(5), [0, 1, 1, 2, 1, 2])

    def test_341(self):
        nested = NestedInteger()
        nested.add(NestedInteger())
        nested.add(NestedInteger(-3))
        iterator = load_solution(341, 'NestedIterator', NestedInteger=NestedInteger)(
            [NestedInteger(0), nested, NestedInteger()]
        )
        self.assertTrue(iterator.hasNext())
        self.assertEqual(iterator.next(), 0)
        self.assertTrue(iterator.hasNext())
        self.assertTrue(iterator.hasNext())
        self.assertEqual(iterator.next(), -3)
        self.assertFalse(iterator.hasNext())

    def test_342(self):
        solve = load_solution(342)().isPowerOfFour
        self.assertTrue(solve(64))
        self.assertFalse(solve(32))
        self.assertFalse(solve(-4))

    def test_343(self):
        solve = load_solution(343)().integerBreak
        self.assertEqual(solve(10), 36)
        self.assertEqual(solve(2), 1)

    def test_344(self):
        letters = list('hello')
        load_solution(344)().reverseString(letters)
        self.assertEqual(letters, list('olleh'))

    def test_345(self):
        self.assertEqual(load_solution(345)().reverseVowels('aBcE'), 'EBca')

    def test_347(self):
        solve = load_solution(347)().topKFrequent
        self.assertCountEqual(solve([1, 1, 1, 2, 2, 3], 2), [1, 2])

    def test_349(self):
        solve = load_solution(349)().intersection
        self.assertCountEqual(solve([1, 2, 2, 1], [2, 2]), [2])

    def test_350(self):
        solve = load_solution(350)().intersect
        self.assertCountEqual(solve([1, 2, 2, 1], [2, 2, 2]), [2, 2])

    def test_352(self):
        stream = load_solution(352, 'SummaryRanges')()
        for value in [1, 3, 7, 2, 6, 2]:
            stream.addNum(value)
        self.assertEqual(stream.getIntervals(), [[1, 3], [6, 7]])

    def test_354(self):
        solve = load_solution(354)().maxEnvelopes
        self.assertEqual(solve([[5, 4], [6, 4], [6, 7], [2, 3]]), 3)
        self.assertEqual(solve([[2, 3], [2, 4], [2, 5]]), 1)

    def test_357(self):
        solve = load_solution(357)().countNumbersWithUniqueDigits
        self.assertEqual(solve(2), 91)
        self.assertEqual(solve(0), 1)

    def test_363(self):
        solve = load_solution(363)().maxSumSubmatrix
        self.assertEqual(solve([[1, 0, 1], [0, -2, 3]], 2), 2)
        self.assertEqual(solve([[2, 2, -1]], 0), -1)

    def test_365(self):
        solve = load_solution(365)().canMeasureWater
        self.assertTrue(solve(3, 5, 4))
        self.assertFalse(solve(2, 6, 5))
        self.assertFalse(solve(1, 2, 4))

    def test_367(self):
        solve = load_solution(367)().isPerfectSquare
        self.assertTrue(solve(49))
        self.assertFalse(solve(50))

    def test_368(self):
        solve = load_solution(368)().largestDivisibleSubset
        self.assertCountEqual(solve([1, 2, 3, 4, 8]), [1, 2, 4, 8])

    def test_371(self):
        solve = load_solution(371)().getSum
        self.assertEqual(solve(-9, 7), -2)
        self.assertEqual(solve(-7, 9), 2)
        self.assertEqual(solve(-3, -4), -7)

    def test_372(self):
        solve = load_solution(372)().superPow
        self.assertEqual(solve(7, [1, 0, 0]), pow(7, 100, 1337))

    def test_373(self):
        solve = load_solution(373)().kSmallestPairs
        self.assertCountEqual(solve([1, 7, 11], [2, 4, 6], 3), [[1, 2], [1, 4], [1, 6]])

    def test_374(self):
        for picked in (1, 7, 20):
            def guess(value):
                return (picked > value) - (picked < value)

            self.assertEqual(load_solution(374, guess=guess)().guessNumber(20), picked)

    def test_375(self):
        self.assertEqual(load_solution(375)().getMoneyAmount(10), 16)

    def test_376(self):
        solve = load_solution(376)().wiggleMaxLength
        self.assertEqual(solve([1, 7, 4, 9, 2, 5]), 6)
        self.assertEqual(solve([1, 1, 1]), 1)

    def test_377(self):
        self.assertEqual(load_solution(377)().combinationSum4([1, 2, 3], 4), 7)

    def test_378(self):
        solve = load_solution(378)().kthSmallest
        self.assertEqual(solve([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8), 13)

    def test_380(self):
        values = load_solution(380, 'RandomizedSet')()
        self.assertTrue(values.insert(1))
        self.assertFalse(values.insert(1))
        self.assertTrue(values.insert(2))
        self.assertTrue(values.remove(1))
        self.assertEqual(values.getRandom(), 2)
        self.assertFalse(values.remove(1))

    def test_381(self):
        values = load_solution(381, 'RandomizedCollection')()
        self.assertTrue(values.insert(1))
        self.assertFalse(values.insert(1))
        self.assertTrue(values.insert(2))
        self.assertTrue(values.remove(1))
        self.assertTrue(values.remove(1))
        self.assertFalse(values.remove(1))
        self.assertEqual(values.getRandom(), 2)

    def test_382(self):
        node = load_solution(382)(linked_list([8]))
        self.assertEqual(node.getRandom(), 8)

    def test_383(self):
        solve = load_solution(383)().canConstruct
        self.assertTrue(solve('aa', 'aab'))
        self.assertFalse(solve('aa', 'ab'))

    def test_384(self):
        obj = load_solution(384)([1, 2, 3])
        self.assertCountEqual(obj.shuffle(), [1, 2, 3])
        self.assertEqual(obj.reset(), [1, 2, 3])

    def test_385(self):
        solve = load_solution(385, NestedInteger=NestedInteger)().deserialize
        self.assertEqual(solve('-123').getInteger(), -123)
        outer, inner = solve('[1,[-3,[]]]').getList()
        self.assertEqual(outer.getInteger(), 1)
        number, empty = inner.getList()
        self.assertEqual(number.getInteger(), -3)
        self.assertEqual(empty.getList(), [])

    def test_386(self):
        self.assertEqual(load_solution(386)().lexicalOrder(13), [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9])

    def test_387(self):
        solve = load_solution(387)().firstUniqChar
        self.assertEqual(solve('loveleetcode'), 2)
        self.assertEqual(solve('aabb'), -1)

    def test_388(self):
        solve = load_solution(388)().lengthLongestPath
        self.assertEqual(solve('dir\n\tsubdir1\n\tsubdir2\n\t\tfile.ext'), 20)
        self.assertEqual(solve('no_file'), 0)

    def test_389(self):
        self.assertEqual(load_solution(389)().findTheDifference('abca', 'aabbc'), 'b')

    def test_390(self):
        self.assertEqual(load_solution(390)().lastRemaining(9), 6)

    def test_391(self):
        solve = load_solution(391)().isRectangleCover
        self.assertTrue(solve([[0, 0, 1, 2], [1, 0, 2, 1], [1, 1, 2, 2]]))
        self.assertFalse(solve([[0, 0, 1, 2], [1, 0, 2, 1]]))

    def test_392(self):
        solve = load_solution(392)().isSubsequence
        self.assertTrue(solve('abc', 'ahbgdc'))
        self.assertFalse(solve('axc', 'ahbgdc'))

    def test_393(self):
        solve = load_solution(393)().validUtf8
        self.assertTrue(solve([197, 130, 1]))
        self.assertFalse(solve([235, 140, 4]))
        self.assertFalse(solve([197]))

    def test_394(self):
        self.assertEqual(load_solution(394)().decodeString('3[a2[c]]'), 'accaccacc')

    def test_395(self):
        self.assertEqual(load_solution(395)().longestSubstring('ababbc', 2), 5)

    def test_396(self):
        self.assertEqual(load_solution(396)().maxRotateFunction([4, 3, 2, 6]), 26)

    def test_397(self):
        solve = load_solution(397)().integerReplacement
        self.assertEqual(solve(8), 3)
        self.assertEqual(solve(7), 4)

    def test_398(self):
        obj = load_solution(398)([1, 2, 3, 3, 3])
        self.assertEqual(obj.pick(2), 1)
        self.assertIn(obj.pick(3), [2, 3, 4])

    def test_399(self):
        solve = load_solution(399)().calcEquation
        queries = [['a', 'c'], ['b', 'a'], ['a', 'a'], ['x', 'x']]
        result = solve([['a', 'b'], ['b', 'c']], [2.0, 3.0], queries)
        self.assertEqual(result, [6.0, 0.5, 1.0, -1.0])

    def test_400(self):
        solve = load_solution(400)().findNthDigit
        self.assertEqual(solve(11), 0)
        self.assertEqual(solve(190), 1)
