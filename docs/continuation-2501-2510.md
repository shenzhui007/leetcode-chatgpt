# Continuation 2501–2510

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2501. Longest Square Streak in an Array](https://leetcode.com/problems/longest-square-streak-in-an-array/) | Medium | Compute streak lengths from larger distinct values to smaller ones | O(n + u log u) | O(u) |
| [2502. Design Memory Allocator](https://leetcode.com/problems/design-memory-allocator/) | Medium | Scan for the leftmost free run and release matching slots | O(n) per operation | O(n) |
| [2503. Maximum Number of Points From Grid Queries](https://leetcode.com/problems/maximum-number-of-points-from-grid-queries/) | Hard | Process increasing thresholds with a min-heap of frontier cells | O(mn log(mn) + q log q) | O(mn + q) |
| [2506. Count Pairs Of Similar Strings](https://leetcode.com/problems/count-pairs-of-similar-strings/) | Easy | Count previous words with the same distinct letter set | O(total characters) | O(n) for a fixed alphabet |
| [2507. Smallest Value After Replacing With Sum of Prime Factors](https://leetcode.com/problems/smallest-value-after-replacing-with-sum-of-prime-factors/) | Medium | Factor each value until its sum stops decreasing | O(sqrt(n) log n) | O(1) |
| [2508. Add Edges to Make Degrees of All Nodes Even](https://leetcode.com/problems/add-edges-to-make-degrees-of-all-nodes-even/) | Hard | Handle zero, two, or four odd-degree nodes using missing edges | O(n + m) | O(n + m) |
| [2509. Cycle Length Queries in a Tree](https://leetcode.com/problems/cycle-length-queries-in-a-tree/) | Hard | Climb the larger heap index until the endpoints meet | O(qn) | O(1) excluding output |

- [2504](https://leetcode.com/problems/concatenate-the-name-and-the-profession/) requires Premium.
- [2505](https://leetcode.com/problems/bitwise-or-of-all-subsequence-sums/) requires Premium.
- [2510](https://leetcode.com/problems/check-if-there-is-a-path-with-equal-number-of-0s-and-1s/) requires Premium.

LeetCode accepted all seven Python3 solutions across 735 test cases.
