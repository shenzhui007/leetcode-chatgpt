# Continuation: 1301–1320

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1301. Number of Paths with Max Score](https://leetcode.com/problems/number-of-paths-with-max-score/) | Hard | Grid DP tracks best score and count of optimal paths | O(n²) | O(n²) |
| [1302. Deepest Leaves Sum](https://leetcode.com/problems/deepest-leaves-sum/) | Medium | Level-order sum overwrites previous levels | O(n) | O(w) |
| [1304. Find N Unique Integers Sum up to Zero](https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/) | Easy | Symmetric positive-negative pairs and optional zero | O(n) | O(n) output |
| [1305. All Elements in Two Binary Search Trees](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/) | Medium | Iterative inorder iterators and sorted merge | O(n+m) | O(h1+h2) excluding output |
| [1306. Jump Game III](https://leetcode.com/problems/jump-game-iii/) | Medium | Graph search over reachable array indices | O(n) | O(n) |
| [1307. Verbal Arithmetic Puzzle](https://leetcode.com/problems/verbal-arithmetic-puzzle/) | Hard | Column-by-column backtracking with carries and unique digits | O(10!·L) worst case | O(L·w) |
| [1309. Decrypt String from Alphabet to Integer Mapping](https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/) | Easy | Parse one-digit or hash-terminated two-digit tokens | O(n) | O(n) output |
| [1310. XOR Queries of a Subarray](https://leetcode.com/problems/xor-queries-of-a-subarray/) | Medium | Prefix XOR cancellation | O(n+q) | O(n) |
| [1311. Get Watched Videos by Your Friends](https://leetcode.com/problems/get-watched-videos-by-your-friends/) | Medium | BFS to exact graph level and frequency sort | O(n+e+v log v) | O(n+v) |
| [1312. Minimum Insertion Steps to Make a String Palindrome](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/) | Hard | One-row interval DP | O(n²) | O(n) |
| [1313. Decompress Run-Length Encoded List](https://leetcode.com/problems/decompress-run-length-encoded-list/) | Easy | Expand frequency-value pairs | O(output size) | O(output size) |
| [1314. Matrix Block Sum](https://leetcode.com/problems/matrix-block-sum/) | Medium | Two-dimensional prefix sums for clipped rectangles | O(mn) | O(mn) |
| [1315. Sum of Nodes with Even-Valued Grandparent](https://leetcode.com/problems/sum-of-nodes-with-even-valued-grandparent/) | Medium | DFS tracks parent and grandparent parity | O(n) | O(h) |
| [1316. Distinct Echo Substrings](https://leetcode.com/problems/distinct-echo-substrings/) | Hard | For each half length track consecutive equality and deduplicate exact half strings | O(n³) worst-case slicing | O(n²) worst case |
| [1317. Convert Integer to the Sum of Two No-Zero Integers](https://leetcode.com/problems/convert-integer-to-the-sum-of-two-no-zero-integers/) | Easy | Test complementary candidates | O(n log n) | O(log n) |
| [1318. Minimum Flips to Make a OR b Equal to c](https://leetcode.com/problems/minimum-flips-to-make-a-or-b-equal-to-c/) | Medium | Count excess ones and missing target ones | O(1) bounded bits | O(1) |
| [1319. Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Medium | Count connected components after checking edge count | O(n+e) | O(n+e) |
| [1320. Minimum Distance to Type a Word Using Two Fingers](https://leetcode.com/problems/minimum-distance-to-type-a-word-using-two-fingers/) | Hard | DP tracks unused finger position while active finger follows typed word | O(26n) | O(26) |

## Verified exclusions

- [1303](https://leetcode.com/problems/find-the-team-size/): official page requires Premium.
- [1308](https://leetcode.com/problems/running-total-for-different-genders/): official page requires Premium.

**Local verification:** 18 tests passed, including randomized exact echo-substring comparisons and maximum-length repeated text.

**Online status (2026-12-10): all 18 in-scope solutions are Accepted; 1000 official testcases passed. Two IDs are documented exclusions.**
