# Continuation: 901–920

The following public LeetCode problems were reviewed against their official
descriptions and solved in Python3.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | Monotonic stack with compressed spans | O(1) amortized per call | O(q) |
| [902. Numbers At Most N Given Digit Set](https://leetcode.com/problems/numbers-at-most-n-given-digit-set/) | Hard | Count shorter lengths and valid prefixes | O(d log b) arithmetic operations | O(d) |
| [903. Valid Permutations for DI Sequence](https://leetcode.com/problems/valid-permutations-for-di-sequence/) | Hard | Rank DP with prefix/suffix sums | O(n²) | O(n) |
| [904. Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Medium | Sliding window of at most two types | O(n) | O(1) |
| [905. Sort Array By Parity](https://leetcode.com/problems/sort-array-by-parity/) | Easy | In-place two-pointer partition | O(n) | O(1) |
| [906. Super Palindromes](https://leetcode.com/problems/super-palindromes/) | Hard | Enumerate palindromic roots and test squares | O(R^(1/4) log R) | O(log R) |
| [907. Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium | Monotonic-stack minimum contributions | O(n) | O(n) |
| [908. Smallest Range I](https://leetcode.com/problems/smallest-range-i/) | Easy | Shrink the original range | O(n) | O(1) |
| [909. Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/) | Medium | BFS over board squares | O(n²) | O(n²) |
| [910. Smallest Range II](https://leetcode.com/problems/smallest-range-ii/) | Medium | Sort and evaluate each split | O(n log n) | O(n) |
| [911. Online Election](https://leetcode.com/problems/online-election/) | Medium | Prefix leaders and binary-search query | O(n) construction, O(log n) query | O(n) |
| [912. Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium | Bottom-up merge sort | O(n log n) | O(n) |
| [913. Cat and Mouse](https://leetcode.com/problems/cat-and-mouse/) | Hard | Retrograde game-state BFS and unresolved draws | O(n³) | O(n²) |
| [914. X of a Kind in a Deck of Cards](https://leetcode.com/problems/x-of-a-kind-in-a-deck-of-cards/) | Easy | GCD of card frequencies | O(n log n) bound | O(n) |
| [915. Partition Array into Disjoint Intervals](https://leetcode.com/problems/partition-array-into-disjoint-intervals/) | Medium | Track prefix maximum and boundary extensions | O(n) | O(1) |
| [916. Word Subsets](https://leetcode.com/problems/word-subsets/) | Medium | Consolidate required character multiplicities | O(L) | O(1) excluding output |
| [917. Reverse Only Letters](https://leetcode.com/problems/reverse-only-letters/) | Easy | Two pointers skipping nonletters | O(n) | O(n) including output |
| [918. Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium | Maximum/minimum Kadane and wraparound | O(n) | O(1) |
| [919. Complete Binary Tree Inserter](https://leetcode.com/problems/complete-binary-tree-inserter/) | Medium | BFS queue of incomplete parents | O(n) initialization, O(1) insertion | O(n+q) |
| [920. Number of Music Playlists](https://leetcode.com/problems/number-of-music-playlists/) | Hard | DP over length and distinct songs used | O(goal·n) | O(n) |

Here q is operation count, d is bound digit count, b is the digit-set size,
R is the upper range bound, and L is total word length.

## Validation

The [batch tests](../tests/test_batch_901_920.py) include 20 per-problem
methods and nine independent comparison methods: direct stock span, numeric
enumeration, complete small permutations, all subarrays, all sign choices,
reference sorting, game-state value iteration, circular subarrays, and
explicit playlists. Online status is recorded in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 2,006/2,006 official testcases passed.**
