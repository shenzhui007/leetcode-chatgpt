# Continuation: 1121–1140

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1122. Relative Sort Array](https://leetcode.com/problems/relative-sort-array/) | Easy | Count values and emit priority groups | O(n+m+V) | O(V) |
| [1123. Lowest Common Ancestor of Deepest Leaves](https://leetcode.com/problems/lowest-common-ancestor-of-deepest-leaves/) | Medium | Iterative postorder returns subtree height and deepest LCA | O(n) | O(n) |
| [1124. Longest Well-Performing Interval](https://leetcode.com/problems/longest-well-performing-interval/) | Medium | Signed prefix sums with earliest occurrence | O(n) | O(n) |
| [1125. Smallest Sufficient Team](https://leetcode.com/problems/smallest-sufficient-team/) | Hard | Skill-mask DP stores shortest team bitset | O(p·2^s) | O(2^s) |
| [1128. Number of Equivalent Domino Pairs](https://leetcode.com/problems/number-of-equivalent-domino-pairs/) | Easy | Count sorted domino keys | O(n) | O(1) fixed values |
| [1129. Shortest Path with Alternating Colors](https://leetcode.com/problems/shortest-path-with-alternating-colors/) | Medium | BFS on node and next required color | O(n+e) | O(n+e) |
| [1130. Minimum Cost Tree From Leaf Values](https://leetcode.com/problems/minimum-cost-tree-from-leaf-values/) | Medium | Decreasing stack with cheapest neighboring maximum | O(n) | O(n) |
| [1131. Maximum of Absolute Value Expression](https://leetcode.com/problems/maximum-of-absolute-value-expression/) | Medium | Max-minus-min over four signed transforms | O(n) | O(1) |
| [1137. N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) | Easy | Rolling triple recurrence | O(n) | O(1) |
| [1138. Alphabet Board Path](https://leetcode.com/problems/alphabet-board-path/) | Medium | Move up and left before down and right | O(n) | O(n) output |
| [1139. Largest 1-Bordered Square](https://leetcode.com/problems/largest-1-bordered-square/) | Medium | Horizontal and vertical run lengths | O(mn·min(m,n)) | O(mn) |
| [1140. Stone Game II](https://leetcode.com/problems/stone-game-ii/) | Medium | Memoized minimax with suffix sums | O(n³) | O(n²) |

## Verified exclusions

- [1121](https://leetcode.com/problems/divide-array-into-increasing-sequences/): official page requires Premium.
- [1126](https://leetcode.com/problems/active-businesses/): official page requires Premium.
- [1127](https://leetcode.com/problems/user-purchase-platform/): official page requires Premium.
- [1132](https://leetcode.com/problems/reported-posts-ii/): official page requires Premium.
- [1133](https://leetcode.com/problems/largest-unique-number/): official page requires Premium.
- [1134](https://leetcode.com/problems/armstrong-number/): official page requires Premium.
- [1135](https://leetcode.com/problems/connecting-cities-with-minimum-cost/): official page requires Premium.
- [1136](https://leetcode.com/problems/parallel-courses/): official page requires Premium.

**Local verification:** 14 tests passed, including brute-force interval, absolute-expression and cost-tree oracles, path validity, and maximum-size cases.

**Online status (2026-12-10): all 12 in-scope solutions are Accepted; 744/744 official testcases passed. Eight IDs are documented exclusions.**
