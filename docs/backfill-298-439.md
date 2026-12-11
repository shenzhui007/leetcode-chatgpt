# Historical backfill: 298–439

Original Python3 solutions for free, previously missing algorithm problems.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [355. Design Twitter](https://leetcode.com/problems/design-twitter/) | Medium | Per-author timestamp lists with heap-merged ten newest posts | O(f log f + 10 log f) feed; O(1) posting | O(posts + follows) |
| [420. Strong Password Checker](https://leetcode.com/problems/strong-password-checker/) | Hard | Required character types and run-length deletion/replacement optimization | O(n) | O(n) |
| [432. All O`one Data Structure](https://leetcode.com/problems/all-oone-data-structure/) | Hard | Doubly linked frequency buckets with key lookups | O(1) average per operation | O(n) |

Remaining gaps in this range are verified in [historical exclusions](historical-exclusions.md).

**Local verification:** all 3 tests passed, including 3000 randomized frequency-bucket operations. Online verification: all 3 Accepted, 101/101 official testcases passed.
