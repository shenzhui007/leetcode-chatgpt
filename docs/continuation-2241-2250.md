# Continuation 2241–2250

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2241. Design an ATM Machine](https://leetcode.com/problems/design-an-atm-machine/) | Medium | Plan a descending-denomination withdrawal, then apply it only if feasible | O(1) per operation | O(1) |
| [2242. Maximum Score of a Node Sequence](https://leetcode.com/problems/maximum-score-of-a-node-sequence/) | Hard | Try each edge as the center and inspect the three highest-scoring neighbors on each side | O(n+m) | O(n) |
| [2243. Calculate Digit Sum of a String](https://leetcode.com/problems/calculate-digit-sum-of-a-string/) | Easy | Repeatedly sum consecutive digit groups | O(n) | O(n) |
| [2244. Minimum Rounds to Complete All Tasks](https://leetcode.com/problems/minimum-rounds-to-complete-all-tasks/) | Medium | Use as many triples as possible and handle the remainder with pairs | O(n) | O(U) |
| [2245. Maximum Trailing Zeros in a Cornered Path](https://leetcode.com/problems/maximum-trailing-zeros-in-a-cornered-path/) | Medium | Combine row and column factor prefix sums at each corner | O(mn log M) | O(mn) |
| [2246. Longest Path With Different Adjacent Characters](https://leetcode.com/problems/longest-path-with-different-adjacent-characters/) | Hard | Process leaves upward and combine each node’s two longest compatible branches | O(n) | O(n) |
| [2248. Intersection of Multiple Arrays](https://leetcode.com/problems/intersection-of-multiple-arrays/) | Easy | Intersect the value sets and sort the result | O(N+U log U) | O(U) |
| [2249. Count Lattice Points Inside a Circle](https://leetcode.com/problems/count-lattice-points-inside-a-circle/) | Medium | Enumerate lattice rows over each disk and deduplicate their points | O(sum(r²)) | O(U) |
| [2250. Count Number of Rectangles Containing Each Point](https://leetcode.com/problems/count-number-of-rectangles-containing-each-point/) | Medium | Group rectangle lengths by height and query lengths above each point’s threshold | O(n log n + qH log(n+1)) | O(n+H) |

- [2247](https://leetcode.com/problems/maximum-cost-of-trip-with-k-highways/) requires Premium.

LeetCode accepted all nine Python3 solutions across 844 test cases.
