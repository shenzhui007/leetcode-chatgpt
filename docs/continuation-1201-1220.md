# Continuation: 1201–1220

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1201. Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) | Medium | Binary search with inclusion-exclusion over LCMs | O(log answer) | O(1) |
| [1202. Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/) | Medium | Disjoint sets and sorted characters within components | O(n log n+p alpha(n)) | O(n) |
| [1203. Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/) | Hard | Topological sort of items and groups, then stable grouping | O(n+m+e) | O(n+m+e) |
| [1206. Design Skiplist](https://leetcode.com/problems/design-skiplist/) | Hard | Random-height linked search towers with duplicate nodes | O(log n) expected operations | O(n) expected |
| [1207. Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences/) | Easy | Compare number of frequencies and unique frequencies | O(n) | O(n) |
| [1208. Get Equal Substrings Within Budget](https://leetcode.com/problems/get-equal-substrings-within-budget/) | Medium | Sliding window over conversion costs | O(n) | O(1) |
| [1209. Remove All Adjacent Duplicates in String II](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/) | Medium | Run-length stack and remove full groups | O(n) | O(n) |
| [1210. Minimum Moves to Reach Target with Rotations](https://leetcode.com/problems/minimum-moves-to-reach-target-with-rotations/) | Hard | BFS of snake tail and orientation | O(n²) | O(n²) |
| [1217. Minimum Cost to Move Chips to The Same Position](https://leetcode.com/problems/minimum-cost-to-move-chips-to-the-same-position/) | Easy | Count parity groups | O(n) | O(1) |
| [1218. Longest Arithmetic Subsequence of Given Difference](https://leetcode.com/problems/longest-arithmetic-subsequence-of-given-difference/) | Medium | DP by ending value | O(n) expected | O(n) |
| [1219. Path with Maximum Gold](https://leetcode.com/problems/path-with-maximum-gold/) | Medium | Backtrack through nonzero cells and restore visited cells | O(g·3^g) worst case | O(g) |
| [1220. Count Vowels Permutation](https://leetcode.com/problems/count-vowels-permutation/) | Hard | Five-state count transitions | O(n) | O(1) |

## Verified exclusions

- [1204](https://leetcode.com/problems/last-person-to-fit-in-the-bus/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1205](https://leetcode.com/problems/monthly-transactions-ii/): official page requires Premium.
- [1211](https://leetcode.com/problems/queries-quality-and-percentage/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1212](https://leetcode.com/problems/team-scores-in-football-tournament/): official page requires Premium.
- [1213](https://leetcode.com/problems/intersection-of-three-sorted-arrays/): official page requires Premium.
- [1214](https://leetcode.com/problems/two-sum-bsts/): official page requires Premium.
- [1215](https://leetcode.com/problems/stepping-numbers/): official page requires Premium.
- [1216](https://leetcode.com/problems/valid-palindrome-iii/): official page requires Premium.

**Local verification:** 12 tests passed, including randomized skip-list operations, graph ordering validity, boundary snake grids, and independent vowel transition counts.

**Online status (2026-12-10): all 12 in-scope solutions are Accepted; 515/515 official testcases passed. Eight IDs are documented exclusions.**
