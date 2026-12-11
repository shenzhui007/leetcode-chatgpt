# Continuation: 941–960

These original Python3 solutions follow the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [941. Valid Mountain Array](https://leetcode.com/problems/valid-mountain-array/) | Easy | Scan strict rising then falling runs | O(n) | O(1) |
| [942. DI String Match](https://leetcode.com/problems/di-string-match/) | Easy | Greedy smallest/largest remaining number | O(n) | O(1) excluding output |
| [943. Find the Shortest Superstring](https://leetcode.com/problems/find-the-shortest-superstring/) | Hard | Pairwise overlaps and subset DP with reconstruction | O(n²·2ⁿ+n²L²) | O(n·2ⁿ) |
| [944. Delete Columns to Make Sorted](https://leetcode.com/problems/delete-columns-to-make-sorted/) | Easy | Check each column independently | O(nm) | O(n) |
| [945. Minimum Increment to Make Array Unique](https://leetcode.com/problems/minimum-increment-to-make-array-unique/) | Medium | Sort then assign smallest feasible distinct values | O(n log n) | O(n) |
| [946. Validate Stack Sequences](https://leetcode.com/problems/validate-stack-sequences/) | Medium | Simulate forced pops | O(n) | O(n) |
| [947. Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/) | Medium | DSU over row and column vertices | O(n log n) amortized bound | O(n) |
| [948. Bag of Tokens](https://leetcode.com/problems/bag-of-tokens/) | Medium | Sort and greedily trade the cheapest/largest tokens | O(n log n) | O(n) |
| [949. Largest Time for Given Digits](https://leetcode.com/problems/largest-time-for-given-digits/) | Medium | Enumerate the 24 digit permutations | O(1) | O(1) |
| [950. Reveal Cards In Increasing Order](https://leetcode.com/problems/reveal-cards-in-increasing-order/) | Medium | Simulate queue order of positions | O(n log n) | O(n) |
| [951. Flip Equivalent Binary Trees](https://leetcode.com/problems/flip-equivalent-binary-trees/) | Medium | Recursive matching with or without flip | O(n) for unique node values | O(h) |
| [952. Largest Component Size by Common Factor](https://leetcode.com/problems/largest-component-size-by-common-factor/) | Hard | Prime-factor ownership plus union by size | O(n√M + √M log log M) bound | O(n+M) bound |
| [953. Verifying an Alien Dictionary](https://leetcode.com/problems/verifying-an-alien-dictionary/) | Easy | Adjacent lexical comparisons using rank map | O(L) | O(1) |
| [954. Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | Medium | Pair values in order of absolute value | O(n log n) | O(n) |
| [955. Delete Columns to Make Sorted II](https://leetcode.com/problems/delete-columns-to-make-sorted-ii/) | Medium | Resolve adjacent ordering greedily by column | O(nm) | O(n) |
| [956. Tallest Billboard](https://leetcode.com/problems/tallest-billboard/) | Hard | Difference DP maximizing shorter support | O(nS) | O(S) |
| [957. Prison Cells After N Days](https://leetcode.com/problems/prison-cells-after-n-days/) | Medium | Detect the cycle in eight-bit states | O(2⁸) | O(2⁸) |
| [958. Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree/) | Medium | BFS; no non-null node after a gap | O(n) | O(n) |
| [959. Regions Cut By Slashes](https://leetcode.com/problems/regions-cut-by-slashes/) | Medium | Expand each square into 3×3 cells, flood fill | O(n²) | O(n²) |
| [960. Delete Columns to Make Sorted III](https://leetcode.com/problems/delete-columns-to-make-sorted-iii/) | Hard | Longest compatible chain of retained columns | O(nm²) | O(m) |

Here L is word length or total text length as appropriate; h is tree height;
M is the largest number and S is the sum of rod lengths.

## Validation

[Local tests](../tests/test_batch_941_960.py) contain one method per problem
and seven independent comparisons, including word permutations, token actions,
GCD graph connectivity, pair search, exhaustive retained-column sets,
support assignments and direct state updates.

Official results are stored in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 2,269/2,269 official testcases passed.**
