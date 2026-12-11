# Continuation: 1281–1300

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1281. Subtract the Product and Sum of Digits of an Integer](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/) | Easy | Digit arithmetic | O(log n) | O(1) |
| [1282. Group the People Given the Group Size They Belong To](https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/) | Medium | Collect people into size-specific buckets | O(n) | O(n) |
| [1283. Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/) | Medium | Binary search monotone ceiling-sum predicate | O(n log V) | O(1) |
| [1284. Minimum Number of Flips to Convert Binary Matrix to Zero Matrix](https://leetcode.com/problems/minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix/) | Hard | BFS over bitmask states using precomputed move XORs | O(mn·2^(mn)) | O(2^(mn)) |
| [1286. Iterator for Combination](https://leetcode.com/problems/iterator-for-combination/) | Medium | Maintain next lexicographic index tuple | O(k) per next | O(k) |
| [1287. Element Appearing More Than 25% In Sorted Array](https://leetcode.com/problems/element-appearing-more-than-25-in-sorted-array/) | Easy | Compare elements one quarter-length apart | O(n) | O(1) |
| [1288. Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium | Sort by start ascending and end descending | O(n log n) | O(n) |
| [1289. Minimum Falling Path Sum II](https://leetcode.com/problems/minimum-falling-path-sum-ii/) | Hard | Track smallest and second-smallest previous row costs | O(n²) | O(n) |
| [1290. Convert Binary Number in a Linked List to Integer](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/) | Easy | Accumulate binary digits | O(n) | O(1) |
| [1291. Sequential Digits](https://leetcode.com/problems/sequential-digits/) | Medium | Enumerate consecutive substrings of 123456789 | O(1) | O(1) output |
| [1292. Maximum Side Length of a Square with Sum Less than or Equal to Threshold](https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/) | Medium | Two-dimensional prefix sums and incremental maximum side | O(mn) | O(mn) |
| [1293. Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | Hard | BFS with remaining elimination budget dominance | O(mnk) | O(mnk) |
| [1295. Find Numbers with Even Number of Digits](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/) | Easy | Count decimal digits of each value | O(total digits) | O(1) |
| [1296. Divide Array in Sets of K Consecutive Numbers](https://leetcode.com/problems/divide-array-in-sets-of-k-consecutive-numbers/) | Medium | Greedy consume multiplicities from smallest remaining value | O(n log n) | O(n) |
| [1297. Maximum Number of Occurrences of a Substring](https://leetcode.com/problems/maximum-number-of-occurrences-of-a-substring/) | Medium | Only count feasible minimum-size sliding substrings | O(n·minSize) | O(n·minSize) |
| [1298. Maximum Candies You Can Get from Boxes](https://leetcode.com/problems/maximum-candies-you-can-get-from-boxes/) | Hard | Process boxes once both ownership and key availability hold | O(n+K+B) | O(n) |
| [1299. Replace Elements with Greatest Element on Right Side](https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/) | Easy | Backward scan tracking suffix maximum | O(n) | O(1) |
| [1300. Sum of Mutated Array Closest to Target](https://leetcode.com/problems/sum-of-mutated-array-closest-to-target/) | Medium | Binary search cap with lower tie preference | O(n log V) | O(1) |

## Verified exclusions

- [1285](https://leetcode.com/problems/find-the-start-and-end-number-of-continuous-ranges/): official page requires Premium.
- [1294](https://leetcode.com/problems/weather-type-in-each-country/): official page requires Premium.

**Local verification:** 18 tests passed, including randomized square-prefix and cap-selection comparisons, lexicographic iterator checks, and maximum-size falling paths.

**Online status (2026-12-10): all 18 in-scope solutions are Accepted; 1541 official testcases passed. Two IDs are documented exclusions.**
