# Continuation 2421–2430

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2421. Number of Good Paths](https://leetcode.com/problems/number-of-good-paths/) | Hard | Process vertices by value and count equal-valued endpoints in each connected component | O(n log n) | O(n) |
| [2423. Remove Letter To Equalize Frequency](https://leetcode.com/problems/remove-letter-to-equalize-frequency/) | Easy | Try decrementing each distinct letter and compare positive frequencies | O(n+U²) | O(U) |
| [2424. Longest Uploaded Prefix](https://leetcode.com/problems/longest-uploaded-prefix/) | Medium | Mark uploads and advance a pointer past each completed prefix | O(1) amortized per upload; O(1) query | O(n) |
| [2425. Bitwise XOR of All Pairings](https://leetcode.com/problems/bitwise-xor-of-all-pairings/) | Medium | Keep an array’s XOR only when the other array has odd length | O(n+m) | O(1) |
| [2426. Number of Pairs Satisfying Inequality](https://leetcode.com/problems/number-of-pairs-satisfying-inequality/) | Hard | Count earlier differences below each threshold with a compressed Fenwick tree | O(n log n) | O(n) |
| [2427. Number of Common Factors](https://leetcode.com/problems/number-of-common-factors/) | Easy | Count divisor pairs of the gcd | O(sqrt(gcd(a,b))) | O(1) |
| [2428. Maximum Sum of an Hourglass](https://leetcode.com/problems/maximum-sum-of-an-hourglass/) | Medium | Evaluate each fixed seven-cell hourglass | O(mn) | O(1) |
| [2429. Minimize XOR](https://leetcode.com/problems/minimize-xor/) | Medium | Adjust the lowest possible bits to achieve the requested popcount | O(B) | O(1) |
| [2430. Maximum Deletions on a String](https://leetcode.com/problems/maximum-deletions-on-a-string/) | Hard | Compute matching prefixes and optimal deletions in reverse suffix order | O(n²) | O(n) |

- [2422](https://leetcode.com/problems/merge-operations-to-turn-array-into-a-palindrome/) requires Premium.

LeetCode accepted all nine Python3 solutions across 837 test cases.
