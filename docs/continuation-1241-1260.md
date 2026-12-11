# Continuation: 1241–1260

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1247. Minimum Swaps to Make Strings Equal](https://leetcode.com/problems/minimum-swaps-to-make-strings-equal/) | Medium | Count opposite mismatch types and pair them | O(n) | O(1) |
| [1248. Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/) | Medium | Prefix odd counts with frequency table | O(n) | O(n) |
| [1249. Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Medium | Track unmatched parentheses indices | O(n) | O(n) |
| [1250. Check If It Is a Good Array](https://leetcode.com/problems/check-if-it-is-a-good-array/) | Hard | Bezout identity via running GCD | O(n log V) | O(1) |
| [1252. Cells with Odd Values in a Matrix](https://leetcode.com/problems/cells-with-odd-values-in-a-matrix/) | Easy | Count odd row and column parity | O(m+n+q) | O(m+n) |
| [1253. Reconstruct a 2-Row Binary Matrix](https://leetcode.com/problems/reconstruct-a-2-row-binary-matrix/) | Medium | Fill mandatory pairs, then distribute single-column ones | O(n) | O(n) output |
| [1254. Number of Closed Islands](https://leetcode.com/problems/number-of-closed-islands/) | Medium | Flood-fill each land component and track boundary contact | O(mn) | O(mn) |
| [1255. Maximum Score Words Formed by Letters](https://leetcode.com/problems/maximum-score-words-formed-by-letters/) | Hard | Backtrack feasible word subsets with shared character counts | O(2^n·L) | O(nL) |
| [1260. Shift 2D Grid](https://leetcode.com/problems/shift-2d-grid/) | Easy | Rotate flattened grid and restore dimensions | O(mn) | O(mn) |

## Verified exclusions

- [1241](https://leetcode.com/problems/number-of-comments-per-post/): official page requires Premium.
- [1242](https://leetcode.com/problems/web-crawler-multithreaded/): official page requires Premium.
- [1243](https://leetcode.com/problems/array-transformation/): official page requires Premium.
- [1244](https://leetcode.com/problems/design-a-leaderboard/): official page requires Premium.
- [1245](https://leetcode.com/problems/tree-diameter/): official page requires Premium.
- [1246](https://leetcode.com/problems/palindrome-removal/): official page requires Premium.
- [1251](https://leetcode.com/problems/average-selling-price/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1256](https://leetcode.com/problems/encode-number/): official page requires Premium.
- [1257](https://leetcode.com/problems/smallest-common-region/): official page requires Premium.
- [1258](https://leetcode.com/problems/synonymous-sentences/): official page requires Premium.
- [1259](https://leetcode.com/problems/handshakes-that-dont-cross/): official page requires Premium.

**Local verification:** 9 tests passed, including randomized odd-subarray comparisons, matrix reconstruction properties, and boundary cases.

**Online status (2026-12-10): all 9 in-scope solutions are Accepted; 539 official testcases passed. Eleven IDs are documented exclusions.**
