# Continuation: 881–900

The 20 problems in this batch were reviewed using their official descriptions
and solved with original Python3 code.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium | Sort and pair lightest with heaviest where possible | O(n log n) | O(n) |
| [882. Reachable Nodes In Subdivided Graph](https://leetcode.com/problems/reachable-nodes-in-subdivided-graph/) | Hard | Dijkstra over weighted original edges; count reachable subdivisions | O((V+E) log(V+E)) | O(V+E) |
| [883. Projection Area of 3D Shapes](https://leetcode.com/problems/projection-area-of-3d-shapes/) | Easy | Count nonempty columns and side maxima | O(n²) | O(n) |
| [884. Uncommon Words from Two Sentences](https://leetcode.com/problems/uncommon-words-from-two-sentences/) | Easy | Count words across both sentences | O(L) | O(L) |
| [885. Spiral Matrix III](https://leetcode.com/problems/spiral-matrix-iii/) | Medium | Follow the outward spiral and keep in-range cells | O(max(m,n)²) | O(1), excluding output |
| [886. Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) | Medium | BFS two-coloring of connected components | O(V+E) | O(V+E) |
| [887. Super Egg Drop](https://leetcode.com/problems/super-egg-drop/) | Hard | Moves-based coverage DP | O(kM) | O(k) |
| [888. Fair Candy Swap](https://leetcode.com/problems/fair-candy-swap/) | Easy | Sum difference and hash lookup | O(n+m) | O(m) |
| [889. Construct Binary Tree from Preorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/) | Medium | Postorder index map and recursive ranges | O(n) | O(n) |
| [890. Find and Replace Pattern](https://leetcode.com/problems/find-and-replace-pattern/) | Medium | Canonical first-appearance signature | O(L) | O(w) excluding output |
| [891. Sum of Subsequence Widths](https://leetcode.com/problems/sum-of-subsequence-widths/) | Hard | Sorted minimum/maximum contributions | O(n log n) | O(n) |
| [892. Surface Area of 3D Shapes](https://leetcode.com/problems/surface-area-of-3d-shapes/) | Easy | Subtract shared faces between adjacent stacks | O(n²) | O(1) |
| [893. Groups of Special-Equivalent Strings](https://leetcode.com/problems/groups-of-special-equivalent-strings/) | Medium | Sort even and odd character subsequences | O(nw log w) | O(nw) |
| [894. All Possible Full Binary Trees](https://leetcode.com/problems/all-possible-full-binary-trees/) | Medium | Memoized immutable shapes, independent node construction | O(Tn) | O(Tn) including output |
| [895. Maximum Frequency Stack](https://leetcode.com/problems/maximum-frequency-stack/) | Hard | Frequency counter and frequency-group stacks | O(1) per operation | O(q) |
| [896. Monotonic Array](https://leetcode.com/problems/monotonic-array/) | Easy | Track both monotonic directions | O(n) | O(1) |
| [897. Increasing Order Search Tree](https://leetcode.com/problems/increasing-order-search-tree/) | Easy | Iterative inorder traversal and relink nodes | O(n) | O(h) |
| [898. Bitwise ORs of Subarrays](https://leetcode.com/problems/bitwise-ors-of-subarrays/) | Medium | Distinct OR values of subarrays ending at each position | O(nb) | O(nb) |
| [899. Orderly Queue](https://leetcode.com/problems/orderly-queue/) | Hard | Lexicographically smallest rotation or full sorting | O(n²) if k=1; O(n log n) otherwise | O(n) |
| [900. RLE Iterator](https://leetcode.com/problems/rle-iterator/) | Medium | Consume counts using a monotonic run pointer | O(n+q) total | O(n) |

M is the minimum required moves, L is total text length, w is word length,
T is the number of output trees, h is tree height, b is bit width, q is the
number of stateful operations.

## Validation

The [batch tests](../tests/test_batch_881_900.py) include 20 per-problem test
methods and eight independent comparisons. These include optimal rescue boat
pairings, expanded subdivided graphs, exhaustive bipartition colorings,
minimax egg dropping, all subsequences, explicit cube faces, direct frequency
stack operations and every subarray OR.
Official online results are recorded in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 1,848/1,848 official testcases passed.**
