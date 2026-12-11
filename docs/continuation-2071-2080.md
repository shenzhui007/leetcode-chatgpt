# Continuation 2071–2080

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2071. Maximum Number of Tasks You Can Assign](https://leetcode.com/problems/maximum-number-of-tasks-you-can-assign/) | Hard | Binary search the task count and match hardest tasks with a worker deque | O(n log n + m log m + K log K) | O(K+n+m) |
| [2073. Time Needed to Buy Tickets](https://leetcode.com/problems/time-needed-to-buy-tickets/) | Easy | Sum purchases each person can make before the target finishes | O(n) | O(1) |
| [2074. Reverse Nodes in Even Length Groups](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/) | Medium | Scan each group and reverse its links when its actual length is even | O(n) | O(1) |
| [2075. Decode the Slanted Ciphertext](https://leetcode.com/problems/decode-the-slanted-ciphertext/) | Medium | Read the row-major matrix diagonally and trim padding | O(n) | O(n) |
| [2076. Process Restricted Friend Requests](https://leetcode.com/problems/process-restricted-friend-requests/) | Hard | Use union-find and check whether a proposed merge joins a restricted pair | O((n+q(r+1)) alpha(n)) | O(n) |
| [2078. Two Furthest Houses With Different Colors](https://leetcode.com/problems/two-furthest-houses-with-different-colors/) | Easy | Check pairs containing either endpoint | O(n) | O(1) |
| [2079. Watering Plants](https://leetcode.com/problems/watering-plants/) | Medium | Simulate remaining water and add the round trip for each refill | O(n) | O(1) |
| [2080. Range Frequency Queries](https://leetcode.com/problems/range-frequency-queries/) | Medium | Index sorted positions for each value and count with two binary searches | O(n) build; O(log n) per query | O(n) |

- [2072](https://leetcode.com/problems/the-winner-university/) requires Premium.
- [2077](https://leetcode.com/problems/paths-in-maze-that-lead-to-same-room/) requires Premium.

LeetCode accepted all eight Python3 solutions across 554 test cases.
