# Continuation: 1321–1340

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1323. Maximum 69 Number](https://leetcode.com/problems/maximum-69-number/) | Easy | Replace first six | O(d) | O(d) |
| [1324. Print Words Vertically](https://leetcode.com/problems/print-words-vertically/) | Medium | Transpose padded word columns and trim right whitespace | O(nw) | O(nw) output |
| [1325. Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value/) | Medium | Iterative postorder prune matching leaves after children | O(n) | O(h) |
| [1326. Minimum Number of Taps to Open to Water a Garden](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/) | Hard | Greedy interval frontier expansion | O(n) | O(n) |
| [1328. Break a Palindrome](https://leetcode.com/problems/break-a-palindrome/) | Medium | Minimize first-half character or change final a | O(n) | O(n) output |
| [1329. Sort the Matrix Diagonally](https://leetcode.com/problems/sort-the-matrix-diagonally/) | Medium | Group by row-column offset, then sort and refill | O(mn log min(m,n)) | O(mn) |
| [1330. Reverse Subarray To Maximize Array Value](https://leetcode.com/problems/reverse-subarray-to-maximize-array-value/) | Hard | Compare end reversals and optimal paired internal edge extrema | O(n) | O(1) |
| [1331. Rank Transform of an Array](https://leetcode.com/problems/rank-transform-of-an-array/) | Easy | Rank sorted distinct values | O(n log n) | O(n) |
| [1332. Remove Palindromic Subsequences](https://leetcode.com/problems/remove-palindromic-subsequences/) | Easy | Two-letter alphabet gives at most two removals | O(n) | O(n) |
| [1333. Filter Restaurants by Vegan-Friendly, Price and Distance](https://leetcode.com/problems/filter-restaurants-by-vegan-friendly-price-and-distance/) | Medium | Filter then sort by rating and identifier descending | O(n log n) | O(n) |
| [1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | Medium | Floyd-Warshall and highest-index tie break | O(n³) | O(n²) |
| [1335. Minimum Difficulty of a Job Schedule](https://leetcode.com/problems/minimum-difficulty-of-a-job-schedule/) | Hard | Partition DP by final day's job block | O(dn²) | O(n) |
| [1337. The K Weakest Rows in a Matrix](https://leetcode.com/problems/the-k-weakest-rows-in-a-matrix/) | Easy | Sort by soldier count then row index | O(mn+m log m) | O(m) |
| [1338. Reduce Array Size to The Half](https://leetcode.com/problems/reduce-array-size-to-the-half/) | Medium | Remove most frequent values first | O(n log n) | O(n) |
| [1339. Maximum Product of Splitted Binary Tree](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/) | Medium | Iterative postorder subtree sums then maximize product | O(n) | O(n) |
| [1340. Jump Game V](https://leetcode.com/problems/jump-game-v/) | Hard | DP in ascending height, scanning until barriers | O(n log n+nd) | O(n) |

## Verified exclusions

- [1321](https://leetcode.com/problems/restaurant-growth/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1322](https://leetcode.com/problems/ads-performance/): official page requires Premium.
- [1327](https://leetcode.com/problems/list-the-products-ordered-in-a-period/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1336](https://leetcode.com/problems/number-of-transactions-per-visit/): official page requires Premium.

**Local verification:** 16 tests passed, including randomized exhaustive small interval-cover and subarray-reversal comparisons.

**Online status (2026-12-10): all 16 in-scope solutions are Accepted; 859 official testcases passed. Four IDs are documented exclusions.**
