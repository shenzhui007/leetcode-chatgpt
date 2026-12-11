# Historical backfill: 444–596

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [466. Count The Repetitions](https://leetcode.com/problems/count-the-repetitions/) | Hard | Cycle detection over ending subsequence pointer | O(\|s1\|·\|s2\|) | O(\|s2\|) |
| [488. Zuma Game](https://leetcode.com/problems/zuma-game/) | Hard | Memoized insertion search with equivalent-move pruning | Exponential in hand size | State cache |
| [519. Random Flip Matrix](https://leetcode.com/problems/random-flip-matrix/) | Medium | Sparse Fisher-Yates index replacement | O(1) expected per flip | O(number of flips) |
| [552. Student Attendance Record II](https://leetcode.com/problems/student-attendance-record-ii/) | Hard | Six-state attendance and trailing-late DP | O(n) | O(1) |
| [564. Find the Closest Palindrome](https://leetcode.com/problems/find-the-closest-palindrome/) | Hard | Mirror neighboring prefixes and digit-boundary candidates | O(L) bounded integer arithmetic | O(L) |
| [587. Erect the Fence](https://leetcode.com/problems/erect-the-fence/) | Hard | Monotone convex hull retains points on collinear boundary edges | O(n log n) | O(n) |
| [591. Tag Validator](https://leetcode.com/problems/tag-validator/) | Hard | Stack parser with a single root and explicit CDATA handling | O(n) | O(n) |
| [592. Fraction Addition and Subtraction](https://leetcode.com/problems/fraction-addition-and-subtraction/) | Medium | Normalize exact rational sum | O(n) bounded denominators | O(n) |

Other gaps in this range are listed in [historical exclusions](historical-exclusions.md).

**Local verification:** eight tests passed, including uniqueness, cycle skipping, Zuma edge cases, and exhaustive small closest-palindrome comparisons. **Online verification:** all eight Accepted, 871/871 total testcases.
