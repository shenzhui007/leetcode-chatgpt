# Continuation: 841–860

The following 20 public problems were reviewed against their official
descriptions. Each solution is AI-generated Python 3 source with local
representative, edge-case and, where useful, differential tests.

| Problem | Difficulty | Main approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [841. Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | Medium | Iterative graph traversal | O(V+E) | O(V) |
| [842. Split Array into Fibonacci Sequence](https://leetcode.com/problems/split-array-into-fibonacci-sequence/) | Medium | Enumerate two bounded seeds; match remaining digits | O(B²n) | O(n) |
| [843. Guess the Word](https://leetcode.com/problems/guess-the-word/) | Hard | Match matrix and minimax partitioning of candidates | O(n²L + gn²) | O(n²) |
| [844. Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) | Easy | Reverse two-pointer scans | O(n+m) | O(1) |
| [845. Longest Mountain in Array](https://leetcode.com/problems/longest-mountain-in-array/) | Medium | Track ascending and descending runs | O(n) | O(1) |
| [846. Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Medium | Count cards; greedy smallest starting value | O(n log n) | O(n) |
| [847. Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | Hard | Multisource BFS over vertex and visited mask | O(E·2ⁿ + n·2ⁿ) | O(n·2ⁿ) |
| [848. Shifting Letters](https://leetcode.com/problems/shifting-letters/) | Medium | Reverse suffix accumulation modulo 26 | O(n) | O(n), including output |
| [849. Maximize Distance to Closest Person](https://leetcode.com/problems/maximize-distance-to-closest-person/) | Medium | Scan occupied seats and gaps | O(n) | O(1) |
| [850. Rectangle Area II](https://leetcode.com/problems/rectangle-area-ii/) | Hard | Coordinate strips and union of y-intervals | O(n² log n) | O(n) |
| [851. Loud and Rich](https://leetcode.com/problems/loud-and-rich/) | Medium | Topological propagation of quietest reachable person | O(V+E) | O(V+E) |
| [852. Peak Index in a Mountain Array](https://leetcode.com/problems/peak-index-in-a-mountain-array/) | Medium | Binary search on slope | O(log n) | O(1) |
| [853. Car Fleet](https://leetcode.com/problems/car-fleet/) | Medium | Sort by position; exact rational comparisons | O(n log n) | O(n) |
| [854. K-Similar Strings](https://leetcode.com/problems/k-similar-strings/) | Hard | BFS fixing the first mismatched character | O(Sn²) | O(Sn) |
| [855. Exam Room](https://leetcode.com/problems/exam-room/) | Medium | Priority queue of empty intervals and neighbor maps | O(log q) amortized per operation | O(q) |
| [856. Score of Parentheses](https://leetcode.com/problems/score-of-parentheses/) | Medium | Add powers of two for primitive pairs | O(n) | O(1) |
| [857. Minimum Cost to Hire K Workers](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/) | Hard | Sort wage/quality ratios and maintain smallest qualities | O(n log n) | O(n) |
| [858. Mirror Reflection](https://leetcode.com/problems/mirror-reflection/) | Medium | GCD reduction and parity | O(log p) | O(1) |
| [859. Buddy Strings](https://leetcode.com/problems/buddy-strings/) | Easy | Compare mismatches and check duplicate characters | O(n) | O(1) for fixed alphabet |
| [860. Lemonade Change](https://leetcode.com/problems/lemonade-change/) | Easy | Greedy change preserving five-dollar bills | O(n) | O(1) |

Notation: B=10 (maximum seed digit count), L=6 for problem 843; g is the
number of guesses; S is the number of visited string states for problem 854;
q is the number of room operations.

## Validation

The [batch tests](../tests/test_batch_841_860.py) contain 20 problem-specific
methods and seven independent comparisons, including a simulated Master with
a bounded guess budget, brute-force swap search, direct room seat selection,
rectangle union by unit cells and exhaustive worker-group selection.
Official online verdicts are tracked separately in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted, with 1,391 of
1,391 official test cases passed.** Source fingerprints match the local files.
