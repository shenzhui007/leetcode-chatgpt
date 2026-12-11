# Continuation 2051–2060

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2053. Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/) | Easy | Count occurrences then traverse the original sequence | O(nL) | O(n) |
| [2054. Two Best Non-Overlapping Events](https://leetcode.com/problems/two-best-non-overlapping-events/) | Medium | Sort by start, then pair each event with a suffix optimum | O(n log n) | O(n) |
| [2055. Plates Between Candles](https://leetcode.com/problems/plates-between-candles/) | Medium | Precompute nearest candles and prefix plate totals | O(n+q) | O(n) |
| [2056. Number of Valid Move Combinations On Chessboard](https://leetcode.com/problems/number-of-valid-move-combinations-on-chessboard/) | Hard | Encode trajectories as time-indexed occupancy bitsets and backtrack disjoint choices | O(n M^n) | O(nM) |
| [2057. Smallest Index With Equal Value](https://leetcode.com/problems/smallest-index-with-equal-value/) | Easy | Scan for the first matching index residue | O(n) | O(1) |
| [2058. Find the Minimum and Maximum Number of Nodes Between Critical Points](https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) | Medium | Track first, previous and adjacent critical-point gaps | O(n) | O(1) |
| [2059. Minimum Operations to Convert Number](https://leetcode.com/problems/minimum-operations-to-convert-number/) | Medium | BFS over eligible intermediate values, allowing an out-of-range goal | O(1001n) | O(1001) |
| [2060. Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) | Hard | Memoize prefix indices and unmatched wildcard length difference | O(mnD) | O(mnD) |

- [2051](https://leetcode.com/problems/the-category-of-each-member-in-the-store/) requires Premium.
- [2052](https://leetcode.com/problems/minimum-cost-to-separate-sentence-into-rows/) requires Premium.

LeetCode accepted all eight Python3 solutions across 1518 test cases.
