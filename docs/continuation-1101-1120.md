# Continuation: 1101–1120

Original Python3 solutions based on the official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1103. Distribute Candies to People](https://leetcode.com/problems/distribute-candies-to-people/) | Easy | Cyclic increasing gifts | O(sqrt(c)+p) | O(p) output |
| [1104. Path In Zigzag Labelled Binary Tree](https://leetcode.com/problems/path-in-zigzag-labelled-binary-tree/) | Medium | Reflect level label then halve to find parent | O(log label) | O(log label) output |
| [1105. Filling Bookcase Shelves](https://leetcode.com/problems/filling-bookcase-shelves/) | Medium | DP over possible final shelf | O(n²) | O(n) |
| [1106. Parsing A Boolean Expression](https://leetcode.com/problems/parsing-a-boolean-expression/) | Hard | Iterative stack reduction of innermost expressions | O(n) | O(n) |
| [1108. Defanging an IP Address](https://leetcode.com/problems/defanging-an-ip-address/) | Easy | Literal character substitution | O(n) | O(n) output |
| [1109. Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | Medium | Difference array and cumulative sum | O(n+q) | O(n) |
| [1110. Delete Nodes And Return Forest](https://leetcode.com/problems/delete-nodes-and-return-forest/) | Medium | Iterative traversal detaches deleted nodes and identifies roots | O(n+d) | O(n+d) |
| [1111. Maximum Nesting Depth of Two Valid Parentheses Strings](https://leetcode.com/problems/maximum-nesting-depth-of-two-valid-parentheses-strings/) | Medium | Assign balanced pair to parity of nesting depth | O(n) | O(1) excluding output |
| [1114. Print in Order](https://leetcode.com/problems/print-in-order/) | Easy | Event ordering between stages | O(1) per call | O(1) |
| [1115. Print FooBar Alternately](https://leetcode.com/problems/print-foobar-alternately/) | Medium | Alternating semaphore permits | O(n) callback calls | O(1) |
| [1116. Print Zero Even Odd](https://leetcode.com/problems/print-zero-even-odd/) | Medium | Three semaphores for zero and alternating integer callbacks | O(n) callback calls | O(1) |
| [1117. Building H2O](https://leetcode.com/problems/building-h2o/) | Medium | Semaphore quotas with per-molecule barrier | O(1) per callback | O(1) |

## Verified exclusions

- [1101](https://leetcode.com/problems/the-earliest-moment-when-everyone-become-friends/): official page requires Premium.
- [1102](https://leetcode.com/problems/path-with-maximum-minimum-value/): official page requires Premium.
- [1107](https://leetcode.com/problems/new-users-daily-count/): official page requires Premium.
- [1112](https://leetcode.com/problems/highest-grade-for-each-student/): official page requires Premium.
- [1113](https://leetcode.com/problems/reported-posts/): official page requires Premium.
- [1118](https://leetcode.com/problems/number-of-days-in-a-month/): official page requires Premium.
- [1119](https://leetcode.com/problems/remove-vowels-from-a-string/): official page requires Premium.
- [1120](https://leetcode.com/problems/maximum-average-subtree/): official page requires Premium.

**Local verification:** 12 tests passed, including deterministic concurrent callback ordering, shuffled molecule threads, deep boolean expressions, and maximum-size cases.

**Online status (2026-12-10): all 12 in-scope solutions are Accepted; 642/642 official testcases passed. Eight IDs are documented exclusions.**
