# Continuation 2271–2280

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2271. Maximum White Tiles Covered by a Carpet](https://leetcode.com/problems/maximum-white-tiles-covered-by-a-carpet/) | Medium | Slide over sorted disjoint intervals and add the partial rightmost interval | O(n log n) | O(n) |
| [2272. Substring With Largest Variance](https://leetcode.com/problems/substring-with-largest-variance/) | Hard | Run Kadane-style dynamic programming for ordered letter pairs | O(nU²) | O(U) |
| [2273. Find Resultant Array After Removing Anagrams](https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/) | Easy | Keep the first word of each run with the same sorted signature | O(total word sorting) | O(max word length) |
| [2274. Maximum Consecutive Floors Without Special Floors](https://leetcode.com/problems/maximum-consecutive-floors-without-special-floors/) | Medium | Measure gaps between sorted special floors and the endpoints | O(n log n) | O(n) |
| [2275. Largest Combination With Bitwise AND Greater Than Zero](https://leetcode.com/problems/largest-combination-with-bitwise-and-greater-than-zero/) | Medium | Count candidates sharing each set bit | O(n log M) | O(1) |
| [2276. Count Integers in Intervals](https://leetcode.com/problems/count-integers-in-intervals/) | Hard | Track covered lengths with an implicit segment tree | O(log U) per add; O(1) per count | O(q log U) |
| [2278. Percentage of Letter in String](https://leetcode.com/problems/percentage-of-letter-in-string/) | Easy | Count occurrences and compute the floored percentage | O(n) | O(1) |
| [2279. Maximum Bags With Full Capacity of Rocks](https://leetcode.com/problems/maximum-bags-with-full-capacity-of-rocks/) | Medium | Fill bags in increasing order of missing rocks | O(n log n) | O(n) |
| [2280. Minimum Lines to Represent a Line Chart](https://leetcode.com/problems/minimum-lines-to-represent-a-line-chart/) | Medium | Sort by day and detect slope changes with cross multiplication | O(n log n) | O(n) |

- [2277](https://leetcode.com/problems/closest-node-to-path-in-tree/) requires Premium.

LeetCode accepted all nine Python3 solutions across 874 test cases.
