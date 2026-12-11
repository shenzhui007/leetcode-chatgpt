# Continuation 2181–2190

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2181. Merge Nodes in Between Zeros](https://leetcode.com/problems/merge-nodes-in-between-zeros/) | Medium | Accumulate each segment and reuse its closing node | O(n) | O(1) |
| [2182. Construct String With Repeat Limit](https://leetcode.com/problems/construct-string-with-repeat-limit/) | Medium | Append the greatest available letter in chunks separated by the next greatest | O(n) | O(n) |
| [2183. Count Array Pairs Divisible by K](https://leetcode.com/problems/count-array-pairs-divisible-by-k/) | Hard | Aggregate numbers by their gcd with k and count compatible divisor classes | O(n log k + D²) | O(D) |
| [2185. Counting Words With a Given Prefix](https://leetcode.com/problems/counting-words-with-a-given-prefix/) | Easy | Count prefix matches | O(nP) | O(1) |
| [2186. Minimum Number of Steps to Make Two Strings Anagram II](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram-ii/) | Medium | Sum the absolute frequency differences for each letter | O(n+m) | O(1) |
| [2187. Minimum Time to Complete Trips](https://leetcode.com/problems/minimum-time-to-complete-trips/) | Medium | Binary search time using the total completed trip count | O(n log T) | O(1) |
| [2188. Minimum Time to Finish the Race](https://leetcode.com/problems/minimum-time-to-finish-the-race/) | Hard | Precompute useful consecutive-lap costs and minimize total time by partitioning laps | O((n+L)D) | O(L+D) |
| [2190. Most Frequent Number Following Key In an Array](https://leetcode.com/problems/most-frequent-number-following-key-in-an-array/) | Easy | Count values immediately following the key | O(n) | O(n) |

- [2184](https://leetcode.com/problems/number-of-ways-to-build-sturdy-brick-wall/) requires Premium.
- [2189](https://leetcode.com/problems/number-of-ways-to-build-house-of-cards/) requires Premium.

LeetCode accepted all eight Python3 solutions across 752 test cases.
