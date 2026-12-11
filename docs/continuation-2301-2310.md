# Continuation 2301–2310

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2301. Match Substring After Replacement](https://leetcode.com/problems/match-substring-after-replacement/) | Hard | Use character masks and Shift-And to track matching pattern prefixes | O((n+mA)ceil(m/w)+R) | O(A ceil(m/w)+R) |
| [2302. Count Subarrays With Score Less Than K](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/) | Hard | Shrink the positive-valued window until its score is below the threshold | O(n) | O(1) |
| [2303. Calculate Amount Paid in Taxes](https://leetcode.com/problems/calculate-amount-paid-in-taxes/) | Easy | Accumulate each supplied bracket’s taxable portion at its rate | O(n) | O(1) |
| [2304. Minimum Path Cost in a Grid](https://leetcode.com/problems/minimum-path-cost-in-a-grid/) | Medium | Relax transitions between consecutive rows | O(mn²) | O(n) |
| [2305. Fair Distribution of Cookies](https://leetcode.com/problems/fair-distribution-of-cookies/) | Medium | Backtrack over bag placements while skipping equivalent loads and pruning by the best maximum | O(k^n) | O(n+k) |
| [2306. Naming a Company](https://leetcode.com/problems/naming-a-company/) | Hard | Group suffix sets by initial letter and count valid swaps between pairs | O(C+26n) | O(C) |
| [2309. Greatest English Letter in Upper and Lower Case](https://leetcode.com/problems/greatest-english-letter-in-upper-and-lower-case/) | Easy | Check descending uppercase letters for both cases | O(n) | O(1) |
| [2310. Sum of Numbers With Units Digit K](https://leetcode.com/problems/sum-of-numbers-with-units-digit-k/) | Medium | Test the first ten feasible counts for matching units digits | O(1) | O(1) |

- [2307](https://leetcode.com/problems/check-for-contradictions-in-equations/) requires Premium.
- [2308](https://leetcode.com/problems/arrange-table-by-gender/) requires Premium.

LeetCode accepted all eight Python3 solutions across 1085 test cases.
