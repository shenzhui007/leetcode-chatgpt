# Historical backfill: 126–197

Original Python3 solution for the missing free algorithm problem.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [126. Word Ladder II](https://leetcode.com/problems/word-ladder-ii/) | Hard | Layered BFS retains all shortest predecessors, followed by iterative path reconstruction | O(N·L²·26 + output size) | O(N·L + predecessor edges) |

## Verified exclusions

- [156](https://leetcode.com/problems/binary-tree-upside-down/): official page requires Premium.
- [157](https://leetcode.com/problems/read-n-characters-given-read4/): official page requires Premium.
- [158](https://leetcode.com/problems/read-n-characters-given-read4-ii-call-multiple-times/): official page requires Premium.
- [159](https://leetcode.com/problems/longest-substring-with-at-most-two-distinct-characters/): official page requires Premium.
- [161](https://leetcode.com/problems/one-edit-distance/): official page requires Premium.
- [163](https://leetcode.com/problems/missing-ranges/): official page requires Premium.
- [170](https://leetcode.com/problems/two-sum-iii-data-structure-design/): official page requires Premium.
- [186](https://leetcode.com/problems/reverse-words-in-a-string-ii/): official page requires Premium.
- [175](https://leetcode.com/problems/combine-two-tables/): SQL/Pandas database task.
- [176](https://leetcode.com/problems/second-highest-salary/): SQL/Pandas database task.
- [177](https://leetcode.com/problems/nth-highest-salary/): SQL/Pandas database task.
- [178](https://leetcode.com/problems/rank-scores/): SQL/Pandas database task.
- [180](https://leetcode.com/problems/consecutive-numbers/): SQL/Pandas database task.
- [181](https://leetcode.com/problems/employees-earning-more-than-their-managers/): SQL/Pandas database task.
- [182](https://leetcode.com/problems/duplicate-emails/): SQL/Pandas database task.
- [183](https://leetcode.com/problems/customers-who-never-order/): SQL/Pandas database task.
- [184](https://leetcode.com/problems/department-highest-salary/): SQL/Pandas database task.
- [185](https://leetcode.com/problems/department-top-three-salaries/): SQL/Pandas database task.
- [196](https://leetcode.com/problems/delete-duplicate-emails/): SQL/Pandas database task.
- [197](https://leetcode.com/problems/rising-temperature/): SQL/Pandas database task.
- [192](https://leetcode.com/problems/word-frequency/): Shell scripting task.
- [193](https://leetcode.com/problems/valid-phone-numbers/): Shell scripting task.
- [194](https://leetcode.com/problems/transpose-file/): Shell scripting task.
- [195](https://leetcode.com/problems/tenth-line/): Shell scripting task.

**Local verification:** shortest-path examples, unreachable target, and multiple shortest predecessors passed. Online verification: 38/38 official testcases passed (Accepted).
