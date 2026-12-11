# Continuation: 981–1000

Original Python3 solutions based on the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | Per-key timestamp lists and binary search | O(1) amortized set; O(log q) get | O(q) |
| [982. Triples with Bitwise AND Equal To Zero](https://leetcode.com/problems/triples-with-bitwise-and-equal-to-zero/) | Hard | Superset zeta transform and bit-set inclusion-exclusion | O(n+b·2ᵇ) | O(2ᵇ) |
| [983. Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets/) | Medium | Backward travel-day DP and binary search | O(n log n) | O(n) |
| [984. String Without AAA or BBB](https://leetcode.com/problems/string-without-aaa-or-bbb/) | Medium | Greedy remaining counts with repeat constraint | O(a+b) | O(a+b) including output |
| [985. Sum of Even Numbers After Queries](https://leetcode.com/problems/sum-of-even-numbers-after-queries/) | Medium | Incremental even sum | O(n+q) | O(1) excluding output |
| [986. Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Medium | Two interval cursors | O(n+m) | O(1) excluding output |
| [987. Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | Hard | Sort node tuples by column, row and value | O(n log n) | O(n) |
| [988. Smallest String Starting From Leaf](https://leetcode.com/problems/smallest-string-starting-from-leaf/) | Medium | Iterative DFS path and reversed leaf comparisons | O(n+sum of leaf depths) | O(h) |
| [989. Add to Array-Form of Integer](https://leetcode.com/problems/add-to-array-form-of-integer/) | Easy | Propagate carry from the end | O(n+log k) | O(n+log k) including output |
| [990. Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Medium | Equality DSU then check inequalities | O(q) for fixed alphabet | O(1) |
| [991. Broken Calculator](https://leetcode.com/problems/broken-calculator/) | Medium | Reverse target using parity | O(log target) | O(1) |
| [992. Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/) | Hard | Difference of two at-most-k sliding-window counts | O(n) | O(k) |
| [993. Cousins in Binary Tree](https://leetcode.com/problems/cousins-in-binary-tree/) | Easy | BFS by depth, compare parents | O(n) | O(w) |
| [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Multisource grid BFS | O(mn) | O(mn) |
| [995. Minimum Number of K Consecutive Bit Flips](https://leetcode.com/problems/minimum-number-of-k-consecutive-bit-flips/) | Hard | Greedy leftmost flip with expiry parity | O(n) | O(n) |
| [996. Number of Squareful Arrays](https://leetcode.com/problems/number-of-squareful-arrays/) | Hard | Multiset state DP with square-compatible transitions | O(sv²) bound | O(sv) bound |
| [997. Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/) | Easy | Net degree count | O(n+q) | O(n) |
| [998. Maximum Binary Tree II](https://leetcode.com/problems/maximum-binary-tree-ii/) | Medium | Insert on the right spine | O(h) | O(1) |
| [999. Available Captures for Rook](https://leetcode.com/problems/available-captures-for-rook/) | Easy | Locate rook and scan four rays | O(1) on fixed board | O(1) |
| [1000. Minimum Cost to Merge Stones](https://leetcode.com/problems/minimum-cost-to-merge-stones/) | Hard | Feasibility and reduced-pile interval DP | O(n³/(k-1)) | O(n²) |

Here b is bit width, q is operation count, h is tree height, w is maximum
tree level width, v is distinct value count, and s is the number of
memoized multiset/last-element states.

## Validation

[Local tests](../tests/test_batch_981_1000.py) cover the 20 problems and
seven independent comparisons: ordered bitwise triples, calendar ticket DP,
all feasible string counts, exact-k subarray enumeration, bit-flip state BFS,
unique permutations and explicit consecutive stone merges.

Official results are recorded in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 1866/1866 official testcases passed.**
