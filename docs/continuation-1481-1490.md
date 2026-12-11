# Continuation 1481–1490

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1481. Least Number of Unique Integers after K Removals](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/) | Medium | Remove the least frequent values first | O(n + d log d) | O(d) |
| [1482. Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Medium | Binary-search the first day with enough disjoint flower runs | O(n log D) | O(1) |
| [1483. Kth Ancestor of a Tree Node](https://leetcode.com/problems/kth-ancestor-of-a-tree-node/) | Hard | Precompute powers-of-two ancestor jumps | O(n log n) build, O(log k) query | O(n log n) |
| [1486. XOR Operation in an Array](https://leetcode.com/problems/xor-operation-in-an-array/) | Easy | XOR consecutive high bits and compute the parity of the low bit | O(1) | O(1) |
| [1487. Making File Names Unique](https://leetcode.com/problems/making-file-names-unique/) | Medium | Advance the next available suffix for each occupied name | O(n) amortized dictionary work | O(n) |
| [1488. Avoid Flood in The City](https://leetcode.com/problems/avoid-flood-in-the-city/) | Medium | Dry full lakes in order of their next rain | O(n log n) | O(n) |
| [1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) | Hard | Compare Kruskal costs with each edge excluded and forced | O(E² alpha(V)) | O(V + E) |

- [1484](https://leetcode.com/problems/group-sold-products-by-the-date/) uses SQL or Pandas.
- [1485](https://leetcode.com/problems/clone-binary-tree-with-random-pointer/) requires Premium.
- [1490](https://leetcode.com/problems/clone-n-ary-tree/) requires Premium.

LeetCode accepted all seven Python3 solutions across 396 test cases.
