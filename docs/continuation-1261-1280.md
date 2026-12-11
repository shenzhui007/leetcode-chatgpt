# Continuation: 1261–1280

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1261. Find Elements in a Contaminated Binary Tree](https://leetcode.com/problems/find-elements-in-a-contaminated-binary-tree/) | Medium | Recover values by traversal and cache membership | O(n) initialization; O(1) query | O(n) |
| [1262. Greatest Sum Divisible by Three](https://leetcode.com/problems/greatest-sum-divisible-by-three/) | Medium | DP on residue modulo three | O(n) | O(1) |
| [1263. Minimum Moves to Move a Box to Their Target Location](https://leetcode.com/problems/minimum-moves-to-move-a-box-to-their-target-location/) | Hard | Zero-one BFS over player and box positions | O((mn)^2) | O((mn)^2) |
| [1266. Minimum Time Visiting All Points](https://leetcode.com/problems/minimum-time-visiting-all-points/) | Easy | Sum Chebyshev distances of consecutive points | O(n) | O(n) for the input slice |
| [1267. Count Servers that Communicate](https://leetcode.com/problems/count-servers-that-communicate/) | Medium | Count occupied cells per row and column | O(mn) | O(m+n) |
| [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium | Sorted products and binary search for each prefix | O(p log p + q² + q log p·L) | O(p) excluding output |
| [1269. Number of Ways to Stay in the Same Place After Some Steps](https://leetcode.com/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/) | Hard | Rolling position DP bounded by round-trip distance | O(steps·min(arrLen,steps)) | O(min(arrLen,steps)) |
| [1275. Find Winner on a Tic Tac Toe Game](https://leetcode.com/problems/find-winner-on-a-tic-tac-toe-game/) | Easy | Signed row, column and diagonal counters | O(n) | O(1) |
| [1276. Number of Burgers with No Waste of Ingredients](https://leetcode.com/problems/number-of-burgers-with-no-waste-of-ingredients/) | Medium | Solve two linear equations | O(1) | O(1) |
| [1277. Count Square Submatrices with All Ones](https://leetcode.com/problems/count-square-submatrices-with-all-ones/) | Medium | One-row DP for largest square ending at each cell | O(mn) | O(n) |
| [1278. Palindrome Partitioning III](https://leetcode.com/problems/palindrome-partitioning-iii/) | Hard | Precompute substring repair cost then partition DP | O(kn²) | O(n²) |

## Verified exclusions

- [1264](https://leetcode.com/problems/page-recommendations/): official page requires Premium.
- [1265](https://leetcode.com/problems/print-immutable-linked-list-in-reverse/): official page requires Premium.
- [1270](https://leetcode.com/problems/read-n-characters-given-read4-ii-call-multiple-times/): official page requires Premium.
- [1271](https://leetcode.com/problems/hexspeak/): official page requires Premium.
- [1272](https://leetcode.com/problems/remove-interval/): official page requires Premium.
- [1273](https://leetcode.com/problems/delete-tree-nodes/): official page requires Premium.
- [1274](https://leetcode.com/problems/number-of-ships-in-a-rectangle/): official page requires Premium.
- [1279](https://leetcode.com/problems/traffic-light-controlled-intersection/): official page requires Premium.
- [1280](https://leetcode.com/problems/students-and-examinations/): database task with SQL/Pandas schema, outside the standard Python3 environment.

**Local verification:** 11 tests passed, including exhaustive subset sums on randomized inputs, maximum-size matrix cases, and box-pushing scenarios.

**Online status (2026-12-10): all 11 in-scope solutions are Accepted; 1543 official testcases passed. Nine IDs are documented exclusions.**
