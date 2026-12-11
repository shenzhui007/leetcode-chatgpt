# Continuation: 1161–1180

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1161. Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | Medium | Level-order BFS and earliest maximum | O(n) | O(w) |
| [1162. As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/) | Medium | Multi-source BFS from all land cells | O(n²) | O(n²) |
| [1163. Last Substring in Lexicographical Order](https://leetcode.com/problems/last-substring-in-lexicographical-order/) | Hard | Two competing suffix starts with matched-prefix skipping | O(n) | O(1) excluding output |
| [1169. Invalid Transactions](https://leetcode.com/problems/invalid-transactions/) | Medium | Group by name and compare time-window city conflicts | O(n²) worst case | O(n) |
| [1170. Compare Strings by Frequency of the Smallest Character](https://leetcode.com/problems/compare-strings-by-frequency-of-the-smallest-character/) | Medium | Histogram of minimum-letter frequencies and suffix sums | O(total characters + 10) | O(1) excluding output |
| [1171. Remove Zero Sum Consecutive Nodes from Linked List](https://leetcode.com/problems/remove-zero-sum-consecutive-nodes-from-linked-list/) | Medium | Two prefix-sum passes jump over maximal zero-sum blocks | O(n) | O(n) |
| [1172. Dinner Plate Stacks](https://leetcode.com/problems/dinner-plate-stacks/) | Hard | Min-heap of nonfull stack indices and right-edge trimming | O(log n) amortized | O(n) |
| [1175. Prime Arrangements](https://leetcode.com/problems/prime-arrangements/) | Easy | Sieve then factorials of prime and nonprime counts | O(n log log n) | O(n) |
| [1177. Can Make Palindrome from Substring](https://leetcode.com/problems/can-make-palindrome-from-substring/) | Medium | Prefix parity masks and odd-letter pair count | O(n+q) | O(n) |
| [1178. Number of Valid Words for Each Puzzle](https://leetcode.com/problems/number-of-valid-words-for-each-puzzle/) | Hard | Count word masks and enumerate puzzle submasks with first letter | O(total word length + 64q) | O(number of masks) |

## Verified exclusions

- [1164](https://leetcode.com/problems/product-price-at-a-given-date/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1165](https://leetcode.com/problems/single-row-keyboard/): official page requires Premium.
- [1166](https://leetcode.com/problems/design-file-system/): official page requires Premium.
- [1167](https://leetcode.com/problems/minimum-cost-to-connect-sticks/): official page requires Premium.
- [1168](https://leetcode.com/problems/optimize-water-distribution-in-a-village/): official page requires Premium.
- [1173](https://leetcode.com/problems/immediate-food-delivery-i/): official page requires Premium.
- [1174](https://leetcode.com/problems/immediate-food-delivery-ii/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1176](https://leetcode.com/problems/diet-plan-performance/): official page requires Premium.
- [1179](https://leetcode.com/problems/reformat-department-table/): database task with SQL/Pandas schema, outside the standard Python3 environment.
- [1180](https://leetcode.com/problems/count-substrings-with-only-one-distinct-letter/): official page requires Premium.

**Local verification:** 12 tests passed, including exhaustive short suffixes, a 400000-character boundary case, randomized stack operations, and brute-force puzzle comparisons.

**Online status (2026-12-10): all 10 in-scope solutions are Accepted; 461/461 official testcases passed. Ten IDs are documented exclusions.**
