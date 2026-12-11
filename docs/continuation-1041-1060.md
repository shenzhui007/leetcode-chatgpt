# Continuation: 1041–1060

Original Python3 solutions based on official public descriptions. The standard-library Python3 scope excludes database-only tasks (SQL/Pandas) and Premium-only problem statements.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1041. Robot Bounded In Circle](https://leetcode.com/problems/robot-bounded-in-circle/) | Medium | Simulate one instruction cycle and check displacement or rotation | O(n) | O(1) |
| [1042. Flower Planting With No Adjacent](https://leetcode.com/problems/flower-planting-with-no-adjacent/) | Medium | Greedy four-coloring of max-degree-three graph | O(n+m) | O(n+m) |
| [1043. Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum/) | Medium | Prefix DP over final segment length | O(nk) | O(n) |
| [1044. Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/) | Hard | Doubling suffix array plus Kasai LCP | O(n log² n) | O(n) |
| [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy | Max heap via negated weights | O(n log n) | O(n) |
| [1047. Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | Easy | Cancel adjacent equal characters with stack | O(n) | O(n) |
| [1048. Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | Medium | Length-ordered deletion predecessor DP | O(nL² + n log n) | O(nL) |
| [1049. Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | Medium | Subset sum with integer bitset | O(nS/w) | O(S/w) |
| [1051. Height Checker](https://leetcode.com/problems/height-checker/) | Easy | Compare input with sorted target | O(n log n) | O(n) |
| [1052. Grumpy Bookstore Owner](https://leetcode.com/problems/grumpy-bookstore-owner/) | Medium | Baseline plus maximum recoverable sliding window | O(n) | O(1) |
| [1053. Previous Permutation With One Swap](https://leetcode.com/problems/previous-permutation-with-one-swap/) | Medium | Rightmost descent and leftmost best smaller successor | O(n) | O(1) |
| [1054. Distant Barcodes](https://leetcode.com/problems/distant-barcodes/) | Medium | Place descending frequencies at alternate positions | O(n+v log v) | O(n+v) |

## Verified exclusions

- [1045. Customers Who Bought All Products](https://leetcode.com/problems/customers-who-bought-all-products/) and [1050. Actors and Directors Who Cooperated At Least Three Times](https://leetcode.com/problems/actors-and-directors-who-cooperated-at-least-three-times/): database tasks with SQL/Pandas schemas, outside the standard Python3 environment.
- [1055](https://leetcode.com/problems/shortest-way-to-form-string/): official page requires Premium.
- [1056](https://leetcode.com/problems/confusing-number/): official page requires Premium.
- [1057](https://leetcode.com/problems/campus-bikes/): official page requires Premium.
- [1058](https://leetcode.com/problems/minimize-rounding-error-to-meet-target/): official page requires Premium.
- [1059](https://leetcode.com/problems/all-paths-from-source-lead-to-destination/): official page requires Premium.
- [1060](https://leetcode.com/problems/missing-element-in-sorted-array/): official page requires Premium.

**Local verification:** 15 tests passed, including exhaustive one-swap permutations, randomized duplicate-substring and stone-partition oracles, and maximum-size cases.

**Online status (2026-12-10): all 12 in-scope solutions are Accepted; 921/921 official testcases passed. Eight IDs are documented exclusions.**
