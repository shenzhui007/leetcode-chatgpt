# Continuation: 1001–1020

Original Python3 solutions based on the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1001. Grid Illumination](https://leetcode.com/problems/grid-illumination/) | Hard | Sparse row, column and diagonal counters | O(l+q) expected | O(l) |
| [1002. Find Common Characters](https://leetcode.com/problems/find-common-characters/) | Easy | Intersect character multisets | O(total text length) | O(number of words) for the input slice |
| [1003. Check If Word Is Valid After Substitutions](https://leetcode.com/problems/check-if-word-is-valid-after-substitutions/) | Medium | Stack cancellation of abc | O(n) | O(n) |
| [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium | Sliding window with zero budget | O(n) | O(1) |
| [1005. Maximize Sum Of Array After K Negations](https://leetcode.com/problems/maximize-sum-of-array-after-k-negations/) | Easy | Flip negative values greedily then use parity | O(n log n) | O(n) for sort |
| [1006. Clumsy Factorial](https://leetcode.com/problems/clumsy-factorial/) | Medium | Evaluate signed multiplicative terms using stack | O(n) | O(n) |
| [1007. Minimum Domino Rotations For Equal Row](https://leetcode.com/problems/minimum-domino-rotations-for-equal-row/) | Medium | Check the two candidates from first domino | O(n) | O(1) |
| [1008. Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | Medium | Monotonic ancestor stack | O(n) | O(h) |
| [1009. Complement of Base 10 Integer](https://leetcode.com/problems/complement-of-base-10-integer/) | Easy | XOR with bit-length mask | O(1) bounded integer | O(1) |
| [1010. Pairs of Songs With Total Durations Divisible by 60](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/) | Medium | Count complementary remainders | O(n) | O(1) |
| [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium | Binary search feasible daily capacity | O(n log sum) | O(1) |
| [1012. Numbers With Repeated Digits](https://leetcode.com/problems/numbers-with-repeated-digits/) | Hard | Count distinct-digit numbers using prefix permutations | O(d²) | O(d) |
| [1013. Partition Array Into Three Parts With Equal Sum](https://leetcode.com/problems/partition-array-into-three-parts-with-equal-sum/) | Easy | Find two nonempty target-sum prefixes | O(n) | O(1) |
| [1014. Best Sightseeing Pair](https://leetcode.com/problems/best-sightseeing-pair/) | Medium | Maintain best left contribution | O(n) | O(1) |
| [1015. Smallest Integer Divisible by K](https://leetcode.com/problems/smallest-integer-divisible-by-k/) | Medium | Modular repunit recurrence | O(k) | O(1) |
| [1016. Binary String With Substrings Representing 1 To N](https://leetcode.com/problems/binary-string-with-substrings-representing-1-to-n/) | Medium | Enumerate bounded binary substrings and count distinct upper-half values | O(m log n) | O(m log n) |
| [1017. Convert to Base -2](https://leetcode.com/problems/convert-to-base-2/) | Medium | Choose parity bit then divide by negative base | O(log n) | O(log n) including output |
| [1018. Binary Prefix Divisible By 5](https://leetcode.com/problems/binary-prefix-divisible-by-5/) | Easy | Streaming modular binary prefix | O(n) | O(1) excluding output |
| [1019. Next Greater Node In Linked List](https://leetcode.com/problems/next-greater-node-in-linked-list/) | Medium | Monotonic stack of unresolved positions | O(n) | O(n) |
| [1020. Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | Medium | Flood boundary-connected land iteratively | O(mn) | O(mn) |

**Local verification:** 22 tests passed, including randomized illumination and partition oracles, exhaustive small binary strings, and boundary cases.

**Online status (2026-12-10): all 20 solutions are Accepted; 1608/1608 official testcases passed.**
