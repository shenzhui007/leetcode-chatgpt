# Continuation: 1141–1160

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | One-row dynamic programming | O(mn) | O(min(m,n)) |
| [1144. Decrease Elements To Make Array Zigzag](https://leetcode.com/problems/decrease-elements-to-make-array-zigzag/) | Medium | Sum decrements for both valley parities | O(n) | O(1) |
| [1145. Binary Tree Coloring Game](https://leetcode.com/problems/binary-tree-coloring-game/) | Medium | Find chosen node and count its three regions | O(n) | O(n) |
| [1146. Snapshot Array](https://leetcode.com/problems/snapshot-array/) | Medium | Per-index sparse version histories and binary search | O(1) amortized set/snap; O(log q) get | O(n+q) |
| [1147. Longest Chunked Palindrome Decomposition](https://leetcode.com/problems/longest-chunked-palindrome-decomposition/) | Hard | Greedily match shortest equal boundary chunks | O(n²) worst case | O(n) slice storage |
| [1154. Day of the Year](https://leetcode.com/problems/day-of-the-year/) | Easy | Gregorian ordinal difference | O(1) | O(1) |
| [1155. Number of Dice Rolls With Target Sum](https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/) | Medium | DP using sliding window of previous dice sums | O(ntarget) | O(target) |
| [1156. Swap For Longest Repeated Character Substring](https://leetcode.com/problems/swap-for-longest-repeated-character-substring/) | Medium | Group runs and join same-letter runs across one gap | O(n) | O(n) |
| [1157. Online Majority Element In Subarray](https://leetcode.com/problems/online-majority-element-in-subarray/) | Hard | Boyer-Moore segment tree with occurrence-index verification | O(n) build; O(log n) query | O(n) |
| [1160. Find Words That Can Be Formed by Characters](https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/) | Easy | Character multiset containment | O(total characters) | O(1) fixed alphabet |

## Verified exclusions

- [1141](https://leetcode.com/problems/user-activity-for-the-past-30-days-i/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1142](https://leetcode.com/problems/user-activity-for-the-past-30-days-ii/): official page requires Premium.
- [1148](https://leetcode.com/problems/article-views-i/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1149](https://leetcode.com/problems/article-views-ii/): official page requires Premium.
- [1150](https://leetcode.com/problems/check-if-a-number-is-majority-element-in-a-sorted-array/): official page requires Premium.
- [1151](https://leetcode.com/problems/minimum-swaps-to-group-all-1s-together/): official page requires Premium.
- [1152](https://leetcode.com/problems/analyze-user-website-visit-pattern/): official page requires Premium.
- [1153](https://leetcode.com/problems/string-transforms-into-another-string/): official page requires Premium.
- [1158](https://leetcode.com/problems/market-analysis-i/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1159](https://leetcode.com/problems/market-analysis-ii/): official page requires Premium.

**Local verification:** 11 tests passed, including randomized range-majority verification, exhaustive short dice and swap cases, and boundary date and LCS tests.

**Online status (2026-12-10): all 10 in-scope solutions are Accepted; 11457/11457 official testcases passed. Ten IDs are documented exclusions.**
