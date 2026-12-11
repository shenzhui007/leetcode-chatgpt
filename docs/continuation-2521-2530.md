# Continuation 2521–2530

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2521. Distinct Prime Factors of Product of Array](https://leetcode.com/problems/distinct-prime-factors-of-product-of-array/) | Medium | Factor each distinct input value and collect its prime divisors | O(n + u sqrt(M)) | O(u + p) |
| [2522. Partition String Into Substrings With Values at Most K](https://leetcode.com/problems/partition-string-into-substrings-with-values-at-most-k/) | Medium | Extend each substring as far as its value permits | O(n) | O(1) |
| [2523. Closest Prime Numbers in Range](https://leetcode.com/problems/closest-prime-numbers-in-range/) | Medium | Sieve to the upper bound and track the smallest consecutive prime gap | O(R log log R) | O(R) |
| [2525. Categorize Box According to Criteria](https://leetcode.com/problems/categorize-box-according-to-criteria/) | Easy | Check dimension, volume, and mass thresholds | O(1) | O(1) |
| [2526. Find Consecutive Integers from a Data Stream](https://leetcode.com/problems/find-consecutive-integers-from-a-data-stream/) | Medium | Track the length of the trailing run of the target value | O(1) per call | O(1) |
| [2527. Find Xor-Beauty of Array](https://leetcode.com/problems/find-xor-beauty-of-array/) | Medium | Cancel equivalent terms and XOR the input values | O(n) | O(1) |
| [2528. Maximize the Minimum Powered City](https://leetcode.com/problems/maximize-the-minimum-powered-city/) | Hard | Binary-search minimum power and greedily add capacity at the farthest useful position | O(n log(k + 2)) | O(n) |
| [2529. Maximum Count of Positive Integer and Negative Integer](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/) | Easy | Count positive and negative values in one pass | O(n) | O(1) |
| [2530. Maximal Score After Applying K Operations](https://leetcode.com/problems/maximal-score-after-applying-k-operations/) | Medium | Repeatedly take the largest value using a heap | O((n + k) log(n + 1)) | O(n) |

- [2524](https://leetcode.com/problems/maximum-frequency-score-of-a-subarray/) requires Premium.

LeetCode accepted all nine Python3 solutions across 565 test cases.
