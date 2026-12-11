# Continuation 2201–2210

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2201. Count Artifacts That Can Be Extracted](https://leetcode.com/problems/count-artifacts-that-can-be-extracted/) | Medium | Check every artifact cell against the set of excavated coordinates | O(D+A) | O(D) |
| [2202. Maximize the Topmost Element After K Moves](https://leetcode.com/problems/maximize-the-topmost-element-after-k-moves/) | Medium | Compare the element uncovered by k pops with the earlier elements that can be put back | O(min(n,k)) | O(1) |
| [2203. Minimum Weighted Subgraph With the Required Paths](https://leetcode.com/problems/minimum-weighted-subgraph-with-the-required-paths/) | Hard | Run Dijkstra from both sources and from the destination in the reversed graph | O((n+m) log(n+m)) | O(n+m) |
| [2206. Divide Array Into Equal Pairs](https://leetcode.com/problems/divide-array-into-equal-pairs/) | Easy | Require an even frequency for every value | O(n) | O(U) |
| [2207. Maximize Number of Subsequences in a String](https://leetcode.com/problems/maximize-number-of-subsequences-in-a-string/) | Medium | Count existing pairs and add the best gain from either endpoint insertion | O(n) | O(1) |
| [2208. Minimum Operations to Halve Array Sum](https://leetcode.com/problems/minimum-operations-to-halve-array-sum/) | Medium | Repeatedly halve the current maximum using a heap and exact scaled integers | O(n log n) | O(n) |
| [2209. Minimum White Tiles After Covering With Carpets](https://leetcode.com/problems/minimum-white-tiles-after-covering-with-carpets/) | Hard | Use suffix DP to decide whether each tile starts a carpet | O(nc) | O(n) |
| [2210. Count Hills and Valleys in an Array](https://leetcode.com/problems/count-hills-and-valleys-in-an-array/) | Easy | Count direction changes while skipping flat steps | O(n) | O(1) |

- [2204](https://leetcode.com/problems/distance-to-a-cycle-in-undirected-graph/) requires Premium.
- [2205](https://leetcode.com/problems/the-number-of-users-that-are-eligible-for-discount/) requires Premium.

LeetCode accepted all eight Python3 solutions across 3581 test cases.
