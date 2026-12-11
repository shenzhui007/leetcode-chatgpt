from collections import namedtuple
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from tests.helpers import TreeNode, linked_list, list_values, load_solution, tree_values


class Legacy401To500Tests(unittest.TestCase):
    def test_401(self):
        solve = load_solution(401)().readBinaryWatch
        self.assertEqual(solve(0), ['0:00'])
        self.assertCountEqual(solve(1), ['1:00', '2:00', '4:00', '8:00', '0:01',
                                         '0:02', '0:04', '0:08', '0:16', '0:32'])

    def test_402(self):
        solve = load_solution(402)().removeKdigits
        self.assertEqual(solve('1432219', 3), '1219')
        self.assertEqual(solve('10200', 1), '200')
        self.assertEqual(solve('10', 2), '0')
        self.assertEqual(solve('112345', 3), '112')
        self.assertEqual(solve('10000', 1), '0')
        self.assertEqual(solve('9' + '0' * 99_996 + '123', 1), '123')

    def test_403(self):
        solve = load_solution(403)().canCross
        self.assertTrue(solve([0, 1, 3, 5, 6, 8, 12, 17]))
        self.assertFalse(solve([0, 1, 2, 3, 4, 8, 9, 11]))

    def test_404(self):
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertEqual(load_solution(404)().sumOfLeftLeaves(root), 24)

    def test_405(self):
        solve = load_solution(405)().toHex
        self.assertEqual(solve(26), '1a')
        self.assertEqual(solve(-1), 'ffffffff')

    def test_406(self):
        solve = load_solution(406)().reconstructQueue
        people = [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]
        self.assertEqual(solve(people), [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]])

    def test_407(self):
        solve = load_solution(407)().trapRainWater
        self.assertEqual(solve([[3, 3, 3], [3, 0, 3], [3, 2, 3]]), 2)
        self.assertEqual(solve([[3, 3], [1, 3]]), 0)

    def test_409(self):
        self.assertEqual(load_solution(409)().longestPalindrome('abccccdd'), 7)

    def test_410(self):
        solve = load_solution(410)().splitArray
        self.assertEqual(solve([7, 2, 5, 10, 8], 2), 18)
        self.assertEqual(solve([1, 4, 4], 3), 4)

    def test_412(self):
        result = load_solution(412)().fizzBuzz(15)
        self.assertEqual(result[:5], ['1', '2', 'Fizz', '4', 'Buzz'])
        self.assertEqual(result[14], 'FizzBuzz')

    def test_413(self):
        solve = load_solution(413)().numberOfArithmeticSlices
        self.assertEqual(solve([1, 2, 3, 4]), 3)
        self.assertEqual(solve([1, 4, 6]), 0)

    def test_414(self):
        solve = load_solution(414)().thirdMax
        self.assertEqual(solve([2, 2, 3, 1]), 1)
        self.assertEqual(solve([-3, -1]), -1)

    def test_415(self):
        self.assertEqual(load_solution(415)().addStrings('999', '11'), '1010')

    def test_416(self):
        solve = load_solution(416)().canPartition
        self.assertTrue(solve([1, 5, 11, 5]))
        self.assertFalse(solve([1, 2, 3, 5]))

    def test_417(self):
        solve = load_solution(417)().pacificAtlantic
        self.assertCountEqual(solve([[1, 2], [4, 3]]), [[0, 1], [1, 0], [1, 1]])
        flat = [[0] * 45 for _ in range(45)]
        self.assertEqual({tuple(cell) for cell in solve(flat)}, {(r, c) for r in range(45) for c in range(45)})

    def test_419(self):
        board = [list('X..X'), list('...X'), list('...X')]
        self.assertEqual(load_solution(419)().countBattleships(board), 2)

    def test_421(self):
        solve = load_solution(421)().findMaximumXOR
        self.assertEqual(solve([3, 10, 5, 25, 2, 8]), 28)
        self.assertEqual(solve([7]), 0)

    def test_423(self):
        self.assertEqual(load_solution(423)().originalDigits('owoztneoer'), '012')

    def test_424(self):
        self.assertEqual(load_solution(424)().characterReplacement('AABABBA', 1), 4)

    def test_427(self):
        node = namedtuple('Node', 'val isLeaf topLeft topRight bottomLeft bottomRight')
        solve = load_solution(427, Node=node)().construct
        root = solve([[1, 0], [0, 1]])
        self.assertFalse(root.isLeaf)
        children = [root.topLeft, root.topRight, root.bottomLeft, root.bottomRight]
        self.assertTrue(all(child.isLeaf for child in children))
        self.assertEqual([child.val for child in children], [1, 0, 0, 1])
        self.assertTrue(solve([[0, 0], [0, 0]]).isLeaf)

    def test_429(self):
        def node(value, *children):
            return SimpleNamespace(val=value, children=list(children))

        solve = load_solution(429)().levelOrder
        root = node(1, node(3, node(5), node(6)), node(2), node(4))
        self.assertEqual(solve(root), [[1], [3, 2, 4], [5, 6]])
        self.assertEqual(solve(None), [])
        values = list(range(1, 10_000))
        self.assertEqual(solve(node(0, *map(node, values))), [[0], values])

    def test_430(self):
        def node(value):
            return SimpleNamespace(val=value, prev=None, next=None, child=None)

        first, second, child, nested = map(node, [1, 2, 3, 4])
        first.next = second
        second.prev = first
        first.child = child
        child.child = nested
        head = load_solution(430)().flatten(first)
        previous = None
        for expected in (first, child, nested, second):
            self.assertIs(head, expected)
            self.assertIs(head.prev, previous)
            self.assertIsNone(head.child)
            previous, head = head, head.next
        self.assertIsNone(head)

    def test_433(self):
        solve = load_solution(433)().minMutation
        self.assertEqual(solve('AACCGGTT', 'AAACGGTA', ['AACCGGTA', 'AAACGGTA']), 2)
        self.assertEqual(solve('AACCGGTT', 'AAACGGTA', []), -1)

    def test_434(self):
        solve = load_solution(434)().countSegments
        self.assertEqual(solve('  hello,   world! '), 2)
        self.assertEqual(solve('   '), 0)

    def test_435(self):
        solve = load_solution(435)().eraseOverlapIntervals
        self.assertEqual(solve([[1, 2], [2, 3], [3, 4], [1, 3]]), 1)

    def test_436(self):
        solve = load_solution(436)().findRightInterval
        self.assertEqual(solve([[3, 4], [2, 3], [1, 2]]), [-1, 0, 1])
        self.assertEqual(solve([[1, 1]]), [0])

    def test_437(self):
        solve = load_solution(437)().pathSum
        root = TreeNode(0, TreeNode(0), TreeNode(0))
        self.assertEqual(solve(root, 0), 5)

    def test_438(self):
        solve = load_solution(438)().findAnagrams
        self.assertEqual(solve('cbaebabacd', 'abc'), [0, 6])
        self.assertEqual(solve('abab', 'ab'), [0, 1, 2])

    def test_440(self):
        solve = load_solution(440)().findKthNumber
        ordered = sorted(range(1, 114), key=str)
        for k, value in enumerate(ordered, 1):
            self.assertEqual(solve(113, k), value)

    def test_441(self):
        solve = load_solution(441)().arrangeCoins
        self.assertEqual(solve(9), 3)
        self.assertEqual(solve(10), 4)

    def test_442(self):
        solve = load_solution(442)().findDuplicates
        self.assertCountEqual(solve([4, 3, 2, 7, 8, 2, 3, 1]), [2, 3])

    def test_443(self):
        chars = list('a' + 'b' * 12 + 'cc')
        size = load_solution(443)().compress(chars)
        self.assertEqual(size, 6)
        self.assertEqual(chars[:size], list('ab12c2'))

    def test_445(self):
        solve = load_solution(445)().addTwoNumbers
        self.assertEqual(list_values(solve(linked_list([9, 9]), linked_list([1]))), [1, 0, 0])

    def test_446(self):
        solve = load_solution(446)().numberOfArithmeticSlices
        self.assertEqual(solve([2, 4, 6, 8, 10]), 7)
        self.assertEqual(solve([7, 7, 7, 7, 7]), 16)

    def test_447(self):
        solve = load_solution(447)().numberOfBoomerangs
        self.assertEqual(solve([[0, 0], [1, 0], [2, 0]]), 2)

    def test_448(self):
        solve = load_solution(448)().findDisappearedNumbers
        self.assertCountEqual(solve([4, 3, 2, 7, 8, 2, 3, 1]), [5, 6])

    def test_449(self):
        codec = load_solution(449, 'Codec')()
        root = TreeNode(5, TreeNode(2, None, TreeNode(4)), TreeNode(8))
        encoded = '5,2,#,4,#,#,8,#,#'
        self.assertEqual(codec.serialize(root), encoded)
        self.assertEqual(tree_values(codec.deserialize(encoded)), tree_values(root))
        self.assertEqual(codec.serialize(None), '')
        self.assertIsNone(codec.deserialize(''))
        root = None
        for i in reversed(range(1200)):
            root = TreeNode(i, None, root)
        node = codec.deserialize(codec.serialize(root))
        for value in range(1200):
            self.assertEqual(node.val, value)
            self.assertIsNone(node.left)
            node = node.right
        self.assertIsNone(node)

    def test_450(self):
        root = TreeNode(5, TreeNode(2), TreeNode(8, TreeNode(6), TreeNode(9)))
        root = load_solution(450)().deleteNode(root, 5)

        def inorder(node):
            return inorder(node.left) + [node.val] + inorder(node.right) if node else []

        self.assertEqual(inorder(root), [2, 6, 8, 9])

    def test_451(self):
        solve = load_solution(451)().frequencySort
        self.assertEqual(solve('bbaccc'), 'cccbba')
        self.assertIn(solve('tree'), ['eert', 'eetr'])

    def test_452(self):
        solve = load_solution(452)().findMinArrowShots
        self.assertEqual(solve([[10, 16], [2, 8], [1, 6], [7, 12]]), 2)
        self.assertEqual(solve([[1, 2], [2, 3]]), 1)

    def test_453(self):
        self.assertEqual(load_solution(453)().minMoves([1, 2, 3]), 3)

    def test_454(self):
        solve = load_solution(454)().fourSumCount
        self.assertEqual(solve([1, 2], [-2, -1], [-1, 2], [0, 2]), 2)

    def test_455(self):
        self.assertEqual(load_solution(455)().findContentChildren([1, 2, 3], [1, 1]), 1)

    def test_456(self):
        solve = load_solution(456)().find132pattern
        self.assertTrue(solve([3, 1, 4, 2]))
        self.assertFalse(solve([1, 2, 2, 3]))

    def test_457(self):
        solve = load_solution(457)().circularArrayLoop
        self.assertTrue(solve([2, -1, 1, 2, 2]))
        self.assertFalse(solve([-1, 2]))

    def test_458(self):
        solve = load_solution(458)().poorPigs
        self.assertEqual(solve(1000, 15, 60), 5)
        self.assertEqual(solve(1, 1, 1), 0)

    def test_459(self):
        solve = load_solution(459)().repeatedSubstringPattern
        self.assertTrue(solve('abcabcabc'))
        self.assertFalse(solve('aba'))

    def test_460(self):
        cache_type = load_solution(460, 'LFUCache')
        cache = cache_type(2)
        cache.put(1, 10)
        cache.put(2, 20)
        self.assertEqual(cache.get(1), 10)
        cache.put(3, 30)
        self.assertEqual(cache.get(2), -1)
        cache.put(3, 31)
        # Both entries have frequency two. Key 1 was accessed earlier.
        cache.put(4, 40)
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 31)
        self.assertEqual(cache.get(4), 40)
        empty = cache_type(0)
        empty.put(1, 10)
        self.assertEqual(empty.get(1), -1)

    def test_461(self):
        self.assertEqual(load_solution(461)().hammingDistance(1, 4), 2)

    def test_462(self):
        self.assertEqual(load_solution(462)().minMoves2([1, 10, 2, 9]), 16)

    def test_463(self):
        self.assertEqual(load_solution(463)().islandPerimeter([[1, 1], [1, 0]]), 8)

    def test_464(self):
        solve = load_solution(464)().canIWin
        self.assertFalse(solve(10, 11))
        self.assertTrue(solve(10, 0))
        self.assertFalse(solve(5, 16))

    def test_467(self):
        self.assertEqual(load_solution(467)().findSubstringInWraproundString('zab'), 6)

    def test_468(self):
        solve = load_solution(468)().validIPAddress
        self.assertEqual(solve('172.16.254.1'), 'IPv4')
        self.assertEqual(solve('2001:0db8:85a3:0:0:8A2E:0370:7334'), 'IPv6')
        for invalid in ('0xab:1:2:3:4:5:6:7', '1:2:3:4:5:6:7:', '256.0.0.1', '01.2.3.4'):
            self.assertEqual(solve(invalid), 'Neither')

    def test_470(self):
        stream = iter([7, 7, 6, 5, 1, 1])
        solve = load_solution(470, rand7=lambda: next(stream))().rand10
        self.assertEqual(solve(), 10)
        self.assertEqual(solve(), 1)

    def test_472(self):
        solve = load_solution(472)().findAllConcatenatedWordsInADict
        words = ['cat', 'cats', 'dog', 'catsdog', 'dogcat', 'rat']
        self.assertCountEqual(solve(words), ['catsdog', 'dogcat'])

    def test_473(self):
        solve = load_solution(473)().makesquare
        self.assertTrue(solve([1, 1, 2, 2, 2]))
        self.assertFalse(solve([3, 3, 3, 3, 4]))

    def test_474(self):
        solve = load_solution(474)().findMaxForm
        self.assertEqual(solve(['10', '0001', '111001', '1', '0'], 5, 3), 4)

    def test_475(self):
        solve = load_solution(475)().findRadius
        self.assertEqual(solve([1, 2, 3, 4], [1, 4]), 1)
        self.assertEqual(solve([1, 5], [2]), 3)

    def test_476(self):
        solve = load_solution(476)().findComplement
        self.assertEqual(solve(5), 2)
        self.assertEqual(solve(1), 0)

    def test_477(self):
        self.assertEqual(load_solution(477)().totalHammingDistance([4, 14, 2]), 6)

    def test_478(self):
        circle = load_solution(478)(4.0, 1.0, -3.0)
        with patch('random.uniform', side_effect=[0.0, 0.25]):
            self.assertEqual(circle.randPoint(), [3.0, -3.0])

    def test_479(self):
        solve = load_solution(479)().largestPalindrome
        self.assertEqual(solve(1), 9)
        self.assertEqual(solve(2), 9009 % 1337)

    def test_480(self):
        solve = load_solution(480)().medianSlidingWindow
        self.assertEqual(solve([1, 3, -1, -3, 5, 3, 6, 7], 3), [1, -1, -1, 3, 5, 6])
        self.assertEqual(solve([1, 2, 2, 3], 2), [1.5, 2.0, 2.5])

    def test_481(self):
        solve = load_solution(481)().magicalString
        self.assertEqual(solve(6), 3)
        self.assertEqual(solve(1), 1)

    def test_482(self):
        self.assertEqual(load_solution(482)().licenseKeyFormatting('2-5g-3-J', 2), '2-5G-3J')

    def test_483(self):
        solve = load_solution(483)().smallestGoodBase
        self.assertEqual(solve('4681'), '8')
        self.assertEqual(solve('1000000000000000000'), '999999999999999999')

    def test_485(self):
        self.assertEqual(load_solution(485)().findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]), 3)

    def test_486(self):
        solution = load_solution(486)()
        for solve in (solution.predictTheWinner, solution.PredictTheWinner):
            self.assertFalse(solve([1, 5, 2]))
            self.assertTrue(solve([1, 5, 233, 7]))
            self.assertTrue(solve([3, 3]))

    def test_491(self):
        solve = load_solution(491)().findSubsequences
        self.assertCountEqual(solve([4, 6, 7, 7]), [
            [4, 6], [4, 6, 7], [4, 6, 7, 7], [4, 7], [4, 7, 7], [6, 7], [6, 7, 7], [7, 7]
        ])

    def test_492(self):
        solve = load_solution(492)().constructRectangle
        self.assertEqual(solve(37), [37, 1])
        self.assertEqual(solve(122), [61, 2])

    def test_493(self):
        self.assertEqual(load_solution(493)().reversePairs([1, 3, 2, 3, 1]), 2)

    def test_494(self):
        solve = load_solution(494)().findTargetSumWays
        self.assertEqual(solve([1, 1, 1, 1, 1], 3), 5)
        self.assertEqual(solve([0, 0, 1], 1), 4)

    def test_495(self):
        solve = load_solution(495)().findPoisonedDuration
        self.assertEqual(solve([1, 2], 2), 3)
        self.assertEqual(solve([1, 4], 2), 4)

    def test_496(self):
        solve = load_solution(496)().nextGreaterElement
        self.assertEqual(solve([4, 1, 2], [1, 3, 4, 2]), [-1, 3, -1])

    def test_497(self):
        sample = load_solution(497)([[1, 1, 2, 2], [7, 7, 9, 8]])
        with patch('random.randint', side_effect=[4, 1, 2, 5, 8, 7]) as draw:
            self.assertEqual(sample.pick(), [1, 2])
            self.assertEqual(draw.call_args_list[1].args, (1, 2))
            self.assertEqual(sample.pick(), [8, 7])
            self.assertEqual(draw.call_args_list[4].args, (7, 9))

    def test_498(self):
        solve = load_solution(498)().findDiagonalOrder
        self.assertEqual(solve([[1, 2, 3], [4, 5, 6]]), [1, 2, 4, 5, 3, 6])

    def test_500(self):
        solve = load_solution(500)().findWords
        self.assertCountEqual(solve(['Hello', 'Alaska', 'Dad', 'Peace']), ['Alaska', 'Dad'])
