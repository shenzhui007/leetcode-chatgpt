# Continuation: 1061–1080

Original Python3 solutions based on the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1061. Lexicographically Smallest Equivalent String](https://leetcode.com/problems/lexicographically-smallest-equivalent-string/) | Medium | Union-find rooted at smallest character | O(n+m) on fixed alphabet | O(len(baseStr)) for joining characters |
| [1071. Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/) | Easy | Commutative concatenation test and gcd lengths | O(n+m) | O(n+m) |
| [1072. Flip Columns For Maximum Number of Equal Rows](https://leetcode.com/problems/flip-columns-for-maximum-number-of-equal-rows/) | Medium | Normalize each row relative to first bit | O(mn) | O(mn) |
| [1073. Adding Two Negabinary Numbers](https://leetcode.com/problems/adding-two-negabinary-numbers/) | Medium | Add least-significant bits with negative-base carry | O(n+m) | O(n+m) including output |
| [1074. Number of Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/) | Hard | Compress pairs of rows and count prefix-sum matches | O(min(m,n)²·max(m,n)) | O(mn) if transposed |
| [1078. Occurrences After Bigram](https://leetcode.com/problems/occurrences-after-bigram/) | Easy | Scan triples of words | O(n) | O(n) |
| [1079. Letter Tile Possibilities](https://leetcode.com/problems/letter-tile-possibilities/) | Medium | Backtrack on remaining letter counts | O(k·P) | O(k+n) |
| [1080. Insufficient Nodes in Root to Leaf Paths](https://leetcode.com/problems/insufficient-nodes-in-root-to-leaf-paths/) | Medium | Iterative postorder pruning according to original leaf sums | O(n) | O(h) |

## Verified exclusions

- [1062](https://leetcode.com/problems/longest-repeating-substring/): official page requires Premium.
- [1063](https://leetcode.com/problems/number-of-valid-subarrays/): official page requires Premium.
- [1064](https://leetcode.com/problems/fixed-point/): official page requires Premium.
- [1065](https://leetcode.com/problems/index-pairs-of-a-string/): official page requires Premium.
- [1066](https://leetcode.com/problems/campus-bikes-ii/): official page requires Premium.
- [1067](https://leetcode.com/problems/digit-count-in-range/): official page requires Premium.
- [1068](https://leetcode.com/problems/product-sales-analysis-i/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1069](https://leetcode.com/problems/product-sales-analysis-ii/): official page requires Premium.
- [1070](https://leetcode.com/problems/product-sales-analysis-iii/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1075](https://leetcode.com/problems/project-employees-i/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1076](https://leetcode.com/problems/project-employees-ii/): official page requires Premium.
- [1077](https://leetcode.com/problems/project-employees-iii/): official page requires Premium.

**Local verification:** 9 tests passed, including randomized submatrices and negabinary arithmetic, maximum-size matrix and deep tree.

**Online status (2026-12-10): all 8 in-scope solutions are Accepted; 878/878 official testcases passed. Twelve IDs are documented exclusions.**
