# Continuation: 1221–1240

Original Python3 solutions based on official public descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [1221. Split a String in Balanced Strings](https://leetcode.com/problems/split-a-string-in-balanced-strings/) | Easy | Count returns to zero balance | O(n) | O(1) |
| [1222. Queens That Can Attack the King](https://leetcode.com/problems/queens-that-can-attack-the-king/) | Medium | Inspect first occupied square on eight chess rays | O(1) fixed board | O(1) |
| [1223. Dice Roll Simulation](https://leetcode.com/problems/dice-roll-simulation/) | Hard | Track final face and run length | O(n·sum rollMax) | O(sum rollMax) |
| [1224. Maximum Equal Frequency](https://leetcode.com/problems/maximum-equal-frequency/) | Hard | Track frequencies of frequencies and three valid deletion patterns | O(n) | O(n) |
| [1226. The Dining Philosophers](https://leetcode.com/problems/the-dining-philosophers/) | Medium | Acquire two fork mutexes in global order to avoid circular waits | O(1) per meal excluding wait | O(1) |
| [1227. Airplane Seat Assignment Probability](https://leetcode.com/problems/airplane-seat-assignment-probability/) | Medium | Symmetry of first and final seats | O(1) | O(1) |
| [1232. Check If It Is a Straight Line](https://leetcode.com/problems/check-if-it-is-a-straight-line/) | Easy | Cross-product collinearity | O(n) | O(1) |
| [1233. Remove Sub-Folders from the Filesystem](https://leetcode.com/problems/remove-sub-folders-from-the-filesystem/) | Medium | Sort paths then compare with last retained ancestor | O(nL log n) | O(n) |
| [1234. Replace the Substring for Balanced String](https://leetcode.com/problems/replace-the-substring-for-balanced-string/) | Medium | Shrink replacement window once external counts satisfy quotas | O(n) | O(1) |
| [1235. Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard | Weighted interval scheduling by sorted end times and binary search | O(n log n) | O(n) |
| [1237. Find Positive Integer Solution for a Given Equation](https://leetcode.com/problems/find-positive-integer-solution-for-a-given-equation/) | Medium | Monotonic two-pointer search across integer grid | O(1000) oracle calls | O(1) excluding output |
| [1238. Circular Permutation in Binary Representation](https://leetcode.com/problems/circular-permutation-in-binary-representation/) | Medium | XOR reflected Gray code by starting value | O(2^n) | O(1) excluding output |
| [1239. Maximum Length of a Concatenated String with Unique Characters](https://leetcode.com/problems/maximum-length-of-a-concatenated-string-with-unique-characters/) | Medium | Iteratively combine disjoint letter masks | O(2^n·n) bound | O(2^n) |
| [1240. Tiling a Rectangle with the Fewest Squares](https://leetcode.com/problems/tiling-a-rectangle-with-the-fewest-squares/) | Hard | Skyline backtracking with symmetry and memoized best depth | Exponential worst case | Exponential memo |

## Verified exclusions

- [1225](https://leetcode.com/problems/report-contiguous-dates/): official page requires Premium.
- [1228](https://leetcode.com/problems/missing-number-in-arithmetic-progression/): official page requires Premium.
- [1229](https://leetcode.com/problems/meeting-scheduler/): official page requires Premium.
- [1230](https://leetcode.com/problems/toss-strange-coins/): official page requires Premium.
- [1231](https://leetcode.com/problems/maximum-subarray-sum-after-one-operation/): official page requires Premium.
- [1236](https://leetcode.com/problems/web-crawler/): official page requires Premium.

**Local verification:** 14 tests passed, including exhaustive short equal-frequency arrays, concurrent dining philosophers callbacks, Gray-code cycle validation and hard rectangle cases.

**Online status (2026-12-10): all 14 in-scope solutions are Accepted; 754 official testcases passed. Six IDs are documented exclusions.**
