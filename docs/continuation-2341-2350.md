# Continuation 2341–2350

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2341. Maximum Number of Pairs in Array](https://leetcode.com/problems/maximum-number-of-pairs-in-array/) | Easy | Use each value’s frequency to count pairs and leftovers | O(n) | O(U) |
| [2342. Max Sum of a Pair With Equal Sum of Digits](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/) | Medium | Keep the largest earlier number for each digit sum | O(nD) | O(U) |
| [2343. Query Kth Smallest Trimmed Number](https://leetcode.com/problems/query-kth-smallest-trimmed-number/) | Medium | Process queries by trim length with incremental stable radix sorting | O(nD+q log q) | O(n+q) |
| [2344. Minimum Deletions to Make Array Divisible](https://leetcode.com/problems/minimum-deletions-to-make-array-divisible/) | Hard | Find the first sorted candidate that divides the common gcd | O(n log n+m log M) | O(n) |
| [2347. Best Poker Hand](https://leetcode.com/problems/best-poker-hand/) | Easy | Classify the hand by matching suits and maximum rank frequency | O(1) | O(1) |
| [2348. Number of Zero-Filled Subarrays](https://leetcode.com/problems/number-of-zero-filled-subarrays/) | Medium | Add the length of the trailing zero run for each position | O(n) | O(1) |
| [2349. Design a Number Container System](https://leetcode.com/problems/design-a-number-container-system/) | Medium | Keep a current value map and lazily prune stale heap entries | O(log q) amortized per operation | O(q) |
| [2350. Shortest Impossible Sequence of Rolls](https://leetcode.com/problems/shortest-impossible-sequence-of-rolls/) | Hard | Count complete consecutive collections of all possible outcomes | O(n) | O(k) |

- [2345](https://leetcode.com/problems/finding-the-number-of-visible-mountains/) requires Premium.
- [2346](https://leetcode.com/problems/compute-the-rank-as-a-percentage/) requires Premium.

LeetCode accepted all eight Python3 solutions across 769 test cases.
