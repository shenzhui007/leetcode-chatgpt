# Continuation: 1021–1040

Original Python3 solutions based on the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1021. Remove Outermost Parentheses](https://leetcode.com/problems/remove-outermost-parentheses/) | Easy | Track nesting depth | O(n) | O(n) output |
| [1022. Sum of Root To Leaf Binary Numbers](https://leetcode.com/problems/sum-of-root-to-leaf-binary-numbers/) | Easy | DFS with incremental value | O(n) | O(h) |
| [1023. Camelcase Matching](https://leetcode.com/problems/camelcase-matching/) | Medium | Subsequence scan allowing extra lowercase letters | O(total query length) | O(1) excluding output |
| [1024. Video Stitching](https://leetcode.com/problems/video-stitching/) | Medium | Sort intervals and greedily extend coverage | O(n log n) | O(n) for sort |
| [1025. Divisor Game](https://leetcode.com/problems/divisor-game/) | Easy | Parity invariant and subtracting one | O(1) | O(1) |
| [1026. Maximum Difference Between Node and Ancestor](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/) | Medium | Iterative DFS with path extrema | O(n) | O(h) |
| [1027. Longest Arithmetic Subsequence](https://leetcode.com/problems/longest-arithmetic-subsequence/) | Medium | DP by ending index and difference | O(n²) | O(n·min(n,V)) |
| [1028. Recover a Tree From Preorder Traversal](https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/) | Hard | Parse depths and maintain ancestor stack | O(n) | O(h) |
| [1029. Two City Scheduling](https://leetcode.com/problems/two-city-scheduling/) | Medium | Sort by cost difference | O(n log n) | O(n) |
| [1030. Matrix Cells in Distance Order](https://leetcode.com/problems/matrix-cells-in-distance-order/) | Easy | Bucket by Manhattan distance | O(rc) | O(rc) including output |
| [1031. Maximum Sum of Two Non-Overlapping Subarrays](https://leetcode.com/problems/maximum-sum-of-two-non-overlapping-subarrays/) | Medium | Prefix sums and best preceding window in both orders | O(n) | O(n) |
| [1032. Stream of Characters](https://leetcode.com/problems/stream-of-characters/) | Hard | Reversed trie and bounded stream buffer | O(L) per query | O(total word length) |
| [1033. Moving Stones Until Consecutive](https://leetcode.com/problems/moving-stones-until-consecutive/) | Medium | Analyze sorted adjacent gaps | O(1) | O(1) |
| [1034. Coloring A Border](https://leetcode.com/problems/coloring-a-border/) | Medium | Discover component and recolor only boundary | O(mn) | O(mn) |
| [1035. Uncrossed Lines](https://leetcode.com/problems/uncrossed-lines/) | Medium | One-row longest common subsequence DP | O(mn) | O(min(m,n)) |
| [1036. Escape a Large Maze](https://leetcode.com/problems/escape-a-large-maze/) | Hard | Bounded flood fills from both endpoints | O(b²) | O(b²) |
| [1037. Valid Boomerang](https://leetcode.com/problems/valid-boomerang/) | Easy | Nonzero signed cross product | O(1) | O(1) |
| [1038. Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium | Reverse inorder accumulation | O(n) | O(h) |
| [1039. Minimum Score Triangulation of Polygon](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/) | Medium | Interval DP over triangle apex | O(n³) | O(n²) |
| [1040. Moving Stones Until Consecutive II](https://leetcode.com/problems/moving-stones-until-consecutive-ii/) | Medium | Sliding window and endpoint exception | O(n log n) | O(n) for sort |

**Local verification:** 22 tests passed, including randomized non-overlapping-window and arithmetic-subsequence comparisons, edge cases, and a deep parentheses input.

**Online status (2026-12-10): all 20 solutions are Accepted; 1925/1925 official testcases passed.**
