# Continuation: 961–980

Original Python3 solutions reviewed against the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [961. N-Repeated Element in Size 2N Array](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/) | Easy | Find the first repeated value with a set | O(n) | O(n) |
| [962. Maximum Width Ramp](https://leetcode.com/problems/maximum-width-ramp/) | Medium | Monotonic start-index stack and reverse scan | O(n) | O(n) |
| [963. Minimum Area Rectangle II](https://leetcode.com/problems/minimum-area-rectangle-ii/) | Medium | Group equal-length diagonals with common midpoint; cross products | O(n⁴) worst-case bound | O(n²) |
| [964. Least Operators to Express Number](https://leetcode.com/problems/least-operators-to-express-number/) | Hard | Memoized signed base-x digit costs | O(logₓ target) states | O(logₓ target) |
| [965. Univalued Binary Tree](https://leetcode.com/problems/univalued-binary-tree/) | Easy | Iterative traversal | O(n) | O(h) |
| [966. Vowel Spellchecker](https://leetcode.com/problems/vowel-spellchecker/) | Medium | Exact, lowercase, and vowel-normalized lookup maps | O(L) | O(L) |
| [967. Numbers With Same Consecutive Differences](https://leetcode.com/problems/numbers-with-same-consecutive-differences/) | Medium | Extend valid digit prefixes | O(2ⁿ) output-sensitive bound | O(2ⁿ) |
| [968. Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/) | Hard | Iterative postorder greedy three-state coverage | O(n) | O(n) |
| [969. Pancake Sorting](https://leetcode.com/problems/pancake-sorting/) | Medium | Place each largest remaining value with at most two flips | O(n²) | O(n) |
| [970. Powerful Integers](https://leetcode.com/problems/powerful-integers/) | Medium | Generate finite power lists and deduplicate sums | O(PQ) | O(PQ) |
| [971. Flip Binary Tree To Match Preorder Traversal](https://leetcode.com/problems/flip-binary-tree-to-match-preorder-traversal/) | Medium | Preorder matching with virtual subtree flips | O(n) | O(h) |
| [972. Equal Rational Numbers](https://leetcode.com/problems/equal-rational-numbers/) | Hard | Exact fractions for repeating decimal representations | O(L) parsing plus integer arithmetic | O(L) |
| [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | Heap-based smallest squared distances | O(n log k) when k>1 | O(k) |
| [974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | Count prefix remainders | O(n) | O(min(n,k)) |
| [975. Odd Even Jump](https://leetcode.com/problems/odd-even-jump/) | Hard | Sorted monotonic stacks for destinations, backward Boolean DP | O(n log n) | O(n) |
| [976. Largest Perimeter Triangle](https://leetcode.com/problems/largest-perimeter-triangle/) | Easy | Sort descending and check adjacent triples | O(n log n) | O(n) |
| [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy | Two-pointer fill from largest square | O(n) | O(n) including output |
| [978. Longest Turbulent Subarray](https://leetcode.com/problems/longest-turbulent-subarray/) | Medium | Track alternating comparison signs | O(n) | O(1) |
| [979. Distribute Coins in Binary Tree](https://leetcode.com/problems/distribute-coins-in-binary-tree/) | Medium | Postorder subtree surplus and edge moves | O(n) | O(h) |
| [980. Unique Paths III](https://leetcode.com/problems/unique-paths-iii/) | Hard | DFS over remaining-cell bitmask | O(4ᵛ) bound | O(v) |

Here h is tree height, L is total text length, P and Q are power list sizes,
and v is the number of traversable cells.

## Validation

[Local tests](../tests/test_batch_961_980.py) include 20 per-problem methods
and seven independent comparisons: all ramps, perpendicular rectangle corners,
small weighted signed-power search, camera subsets, all divisible subarrays,
direct odd/even jump destinations and all turbulent ranges.
Online results are tracked in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 2,086/2,086 official testcases passed.**
