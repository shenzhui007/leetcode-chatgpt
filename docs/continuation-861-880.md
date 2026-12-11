# Continuation: 861–880

These 20 public problems were reviewed against their official descriptions.
The Python 3 solutions were generated for the repository and locally tested.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [861. Score After Flipping Matrix](https://leetcode.com/problems/score-after-flipping-matrix/) | Medium | Implicit row flips and column majority | O(mn) | O(1) |
| [862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | Prefix sums with a monotonic deque | O(n) | O(n) |
| [863. All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium | Parent pointers and BFS | O(n) | O(n) |
| [864. Shortest Path to Get All Keys](https://leetcode.com/problems/shortest-path-to-get-all-keys/) | Hard | Grid BFS with collected-key mask | O(mn·2ᵏ) | O(mn·2ᵏ) |
| [865. Smallest Subtree with all the Deepest Nodes](https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/) | Medium | Postorder height and subtree root | O(n) | O(h) |
| [866. Prime Palindrome](https://leetcode.com/problems/prime-palindrome/) | Medium | Generate odd-length palindromes and test primality | O(P√A) | O(log A) |
| [867. Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy | Zip columns into rows | O(mn) | O(mn) including output |
| [868. Binary Gap](https://leetcode.com/problems/binary-gap/) | Easy | Scan set-bit positions | O(log n) | O(1) |
| [869. Reordered Power of 2](https://leetcode.com/problems/reordered-power-of-2/) | Medium | Compare digit multisets of powers | O(31·d log d) | O(d) |
| [870. Advantage Shuffle](https://leetcode.com/problems/advantage-shuffle/) | Medium | Sort and allocate high or low values greedily | O(n log n) | O(n) |
| [871. Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | Hard | Max-heap of fuel at reachable stations | O(n log n) | O(n) |
| [872. Leaf-Similar Trees](https://leetcode.com/problems/leaf-similar-trees/) | Easy | DFS leaf sequences | O(n+m) | O(n+m) |
| [873. Length of Longest Fibonacci Subsequence](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/) | Medium | Pair-index DP | O(n²) | O(n²) |
| [874. Walking Robot Simulation](https://leetcode.com/problems/walking-robot-simulation/) | Medium | Stepwise motion with obstacle hash set | O(c+b) | O(b) |
| [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | Binary search over feasible eating speed | O(n log M) | O(1) |
| [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | Fast and slow pointers | O(n) | O(1) |
| [877. Stone Game](https://leetcode.com/problems/stone-game/) | Medium | Parity strategy under the stated constraints | O(1) | O(1) |
| [878. Nth Magical Number](https://leetcode.com/problems/nth-magical-number/) | Hard | Binary search with inclusion-exclusion and LCM | O(log(n·min(a,b))) | O(1) |
| [879. Profitable Schemes](https://leetcode.com/problems/profitable-schemes/) | Hard | 0/1 DP over people and capped profit | O(g·n·p) | O(np) |
| [880. Decoded String at Index](https://leetcode.com/problems/decoded-string-at-index/) | Medium | Reverse encoded-length arithmetic | O(n) | O(1) |

Here h is tree height, k is the key count, P is the number of palindrome
candidates up to the answer A, d is digit count, c is command count, b is
obstacle count, M is maximum pile size, g is crime count, and p is the required
profit plus one.

## Validation

The [batch tests](../tests/test_batch_861_880.py) include 20 problem-specific
tests and seven independent comparisons. These compare against exhaustive
row/column flips, all subarrays, primality brute force, all small permutations,
refueling dynamic programming, exhaustive subsets, and explicit decoding.
Official online status is tracked separately in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 2,075/2,075 official testcases passed.**
