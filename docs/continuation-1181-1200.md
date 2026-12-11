# Continuation: 1181–1200

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1184. Distance Between Bus Stops](https://leetcode.com/problems/distance-between-bus-stops/) | Easy | Sum one circular arc and its complement | O(n) | O(1) |
| [1185. Day of the Week](https://leetcode.com/problems/day-of-the-week/) | Easy | Gregorian calendar weekday | O(1) | O(1) |
| [1186. Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/) | Medium | Kadane states with and without removal | O(n) | O(n) for the input slice |
| [1187. Make Array Strictly Increasing](https://leetcode.com/problems/make-array-strictly-increasing/) | Hard | DP over final value with minimum replacements | O(nm log m) | O(m) |
| [1189. Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/) | Easy | Minimum character multiplicity quota | O(n) | O(1) |
| [1190. Reverse Substrings Between Each Pair of Parentheses](https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/) | Medium | Match parentheses and traverse by reversing direction at pairs | O(n) | O(n) |
| [1191. K-Concatenation Maximum Sum](https://leetcode.com/problems/k-concatenation-maximum-sum/) | Medium | Kadane on up to two copies plus positive middle sum | O(n) | O(1) |
| [1192. Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | Hard | Iterative DFS low-link bridge discovery in an undirected graph | O(n+e) | O(n+e) |
| [1195. Fizz Buzz Multithreaded](https://leetcode.com/problems/fizz-buzz-multithreaded/) | Medium | Condition variable coordinates callbacks by current value | O(n) callback calls | O(1) |
| [1200. Minimum Absolute Difference](https://leetcode.com/problems/minimum-absolute-difference/) | Easy | Sort then inspect adjacent differences | O(n log n) | O(n) for sorting/output |

## Verified exclusions

- [1181](https://leetcode.com/problems/before-and-after-puzzle/): official page requires Premium.
- [1182](https://leetcode.com/problems/shortest-distance-to-target-color/): official page requires Premium.
- [1183](https://leetcode.com/problems/maximum-number-of-ones/): official page requires Premium.
- [1188](https://leetcode.com/problems/design-bounded-blocking-queue/): official page requires Premium.
- [1193](https://leetcode.com/problems/monthly-transactions-i/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1194](https://leetcode.com/problems/tournament-winners/): official page requires Premium.
- [1196](https://leetcode.com/problems/how-many-apples-can-you-put-into-the-basket/): official page requires Premium.
- [1197](https://leetcode.com/problems/minimum-knight-moves/): official page requires Premium.
- [1198](https://leetcode.com/problems/find-smallest-common-element-in-all-rows/): official page requires Premium.
- [1199](https://leetcode.com/problems/minimum-time-to-build-blocks/): official page requires Premium.

**Local verification:** 12 tests passed, including randomized maximum-subarray and bridge comparisons, 100000-node graphs, and concurrent FizzBuzz callback tests.

**Online status (2026-12-10): all 10 in-scope solutions are Accepted; 325/325 official testcases passed. Ten IDs are documented exclusions.**
