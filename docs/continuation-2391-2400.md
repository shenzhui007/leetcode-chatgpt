# Continuation 2391–2400

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2391. Minimum Amount of Time to Collect Garbage](https://leetcode.com/problems/minimum-amount-of-time-to-collect-garbage/) | Medium | Add pickup time and each vehicle’s distance to its final stop | O(n+C) | O(1) |
| [2392. Build a Matrix With Conditions](https://leetcode.com/problems/build-a-matrix-with-conditions/) | Hard | Topologically sort the row and column constraints independently | O(k²+r+c) | O(k+r+c) |
| [2395. Find Subarrays With Equal Sum](https://leetcode.com/problems/find-subarrays-with-equal-sum/) | Easy | Look for a duplicate adjacent pair sum | O(n) | O(n) |
| [2396. Strictly Palindromic Number](https://leetcode.com/problems/strictly-palindromic-number/) | Medium | Use base n-2 as a counterexample for every allowed input | O(1) | O(1) |
| [2397. Maximum Rows Covered by Columns](https://leetcode.com/problems/maximum-rows-covered-by-columns/) | Medium | Enumerate selected column masks and test each row mask | O(mn+(m+k) C(n,k)) | O(m+k) |
| [2398. Maximum Number of Robots Within Budget](https://leetcode.com/problems/maximum-number-of-robots-within-budget/) | Hard | Track the maximum charging cost with a monotone deque inside a sliding window | O(n) | O(n) |
| [2399. Check Distances Between Same Letters](https://leetcode.com/problems/check-distances-between-same-letters/) | Easy | Compare each second occurrence with its recorded first occurrence | O(n) | O(1) |
| [2400. Number of Ways to Reach a Position After Exactly k Steps](https://leetcode.com/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/) | Medium | Derive the required number of forward steps and choose their positions | O(k) arithmetic operations | O(1) auxiliary variables |

- [2393](https://leetcode.com/problems/count-strictly-increasing-subarrays/) requires Premium.
- [2394](https://leetcode.com/problems/employees-with-deductions/) requires Premium.

LeetCode accepted all eight Python3 solutions across 792 test cases.
