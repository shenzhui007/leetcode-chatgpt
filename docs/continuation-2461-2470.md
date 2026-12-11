# Continuation 2461–2470

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2461. Maximum Sum of Distinct Subarrays With Length K](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/) | Medium | Maintain the window sum and a frequency map | O(n) | O(k) |
| [2462. Total Cost to Hire K Workers](https://leetcode.com/problems/total-cost-to-hire-k-workers/) | Medium | Use two heaps with a disjoint range of unseen candidates | O(c + k log(c + 1)) | O(c) |
| [2463. Minimum Total Distance Traveled](https://leetcode.com/problems/minimum-total-distance-traveled/) | Hard | Assign contiguous blocks of sorted robots to sorted factories | O(fr² + f log f + r log r) | O(f + r) |
| [2465. Number of Distinct Averages](https://leetcode.com/problems/number-of-distinct-averages/) | Easy | Pair sorted extremes and count distinct sums | O(n log n) | O(n) |
| [2466. Count Ways To Build Good Strings](https://leetcode.com/problems/count-ways-to-build-good-strings/) | Medium | Count strings by ending length | O(high) | O(high) |
| [2467. Most Profitable Path in a Tree](https://leetcode.com/problems/most-profitable-path-in-a-tree/) | Medium | Compare arrival times along the rooted tree and accumulate root-to-leaf profit | O(n) | O(n) |
| [2468. Split Message Based on Limit](https://leetcode.com/problems/split-message-based-on-limit/) | Hard | Scan part counts using digit totals, then construct the smallest valid split | O(n log n) | O(1) excluding output |
| [2469. Convert the Temperature](https://leetcode.com/problems/convert-the-temperature/) | Easy | Apply both affine conversion formulas | O(1) | O(1) |
| [2470. Number of Subarrays With LCM Equal to K](https://leetcode.com/problems/number-of-subarrays-with-lcm-equal-to-k/) | Medium | Merge equal suffix LCMs and discard values that cannot divide k | O(n log² k) | O(log k) |

- [2464](https://leetcode.com/problems/minimum-subarrays-in-a-valid-split/) requires Premium.

LeetCode accepted all nine Python3 solutions across 671 test cases.
