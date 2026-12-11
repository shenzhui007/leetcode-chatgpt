# Continuation: 1081–1100

Original Python3 solutions based on the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1081. Smallest Subsequence of Distinct Characters](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/) | Medium | Monotonic stack with last occurrences | O(n) | O(1) for fixed alphabet |
| [1089. Duplicate Zeros](https://leetcode.com/problems/duplicate-zeros/) | Easy | Backward virtual write pointer | O(n) | O(1) |
| [1090. Largest Values From Labels](https://leetcode.com/problems/largest-values-from-labels/) | Medium | Descending value greedy with label quotas | O(n log n) | O(n) |
| [1091. Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium | Eight-neighbor BFS | O(n²) | O(n²) |
| [1092. Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/) | Hard | LCS length DP and reverse reconstruction | O(mn) | O(mn) |
| [1093. Statistics from a Large Sample](https://leetcode.com/problems/statistics-from-a-large-sample/) | Medium | Histogram weighted statistics and two median order statistics | O(256) | O(1) |
| [1094. Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium | Difference array for passenger load | O(n+U) | O(U) |
| [1095. Find in Mountain Array](https://leetcode.com/problems/find-in-mountain-array/) | Hard | Cache interface calls; binary search peak and both slopes | O(log n) | O(log n) |
| [1096. Brace Expansion II](https://leetcode.com/problems/brace-expansion-ii/) | Hard | Recursive descent for union and Cartesian concatenation | O(n·R·C) output-sensitive upper bound | Output-sensitive |

## Verified exclusions

- [1082](https://leetcode.com/problems/sales-analysis-i/): official page requires Premium.
- [1083](https://leetcode.com/problems/sales-analysis-ii/): official page requires Premium.
- [1084](https://leetcode.com/problems/sales-analysis-iii/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1085](https://leetcode.com/problems/sum-of-digits-in-the-minimum-number/): official page requires Premium.
- [1086](https://leetcode.com/problems/high-five/): official page requires Premium.
- [1087](https://leetcode.com/problems/brace-expansion/): official page requires Premium.
- [1088](https://leetcode.com/problems/confusing-number-ii/): official page requires Premium.
- [1097](https://leetcode.com/problems/game-play-analysis-v/): official page requires Premium.
- [1098](https://leetcode.com/problems/unpopular-books/): official page requires Premium.
- [1099](https://leetcode.com/problems/two-sum-less-than-k/): official page requires Premium.
- [1100](https://leetcode.com/problems/find-k-length-substrings-with-no-repeated-characters/): official page requires Premium.

**Local verification:** 9 tests passed, including exhaustive short zero-duplication inputs, supersequence properties, and the mountain array API call limit.

**Online status (2026-12-10): all 9 in-scope solutions are Accepted; 634/634 official testcases passed. Eleven IDs are documented exclusions.**
