# Continuation: 921–940

Original Python3 solutions based on the official public problem descriptions.

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [921. Minimum Add to Make Parentheses Valid](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/) | Medium | Count unmatched opening and closing parentheses | O(n) | O(1) |
| [922. Sort Array By Parity II](https://leetcode.com/problems/sort-array-by-parity-ii/) | Easy | Two parity-index pointers | O(n) | O(1) |
| [923. 3Sum With Multiplicity](https://leetcode.com/problems/3sum-with-multiplicity/) | Medium | Count ordered value triples and combinations | O(n+v²) | O(v) |
| [924. Minimize Malware Spread](https://leetcode.com/problems/minimize-malware-spread/) | Hard | Defensive graph problem: connected components and uniquely affected component size | O(n²) | O(n) |
| [925. Long Pressed Name](https://leetcode.com/problems/long-pressed-name/) | Easy | Match name characters; allow repeats in typed runs | O(n+m) | O(1) |
| [926. Flip String to Monotone Increasing](https://leetcode.com/problems/flip-string-to-monotone-increasing/) | Medium | Running one-count and minimum flip DP | O(n) | O(1) |
| [927. Three Equal Parts](https://leetcode.com/problems/three-equal-parts/) | Hard | Align the three equal one-count segments | O(n) | O(n) |
| [928. Minimize Malware Spread II](https://leetcode.com/problems/minimize-malware-spread-ii/) | Hard | Defensive graph problem: clean components adjacent to exactly one initial node | O(n²) | O(n) |
| [929. Unique Email Addresses](https://leetcode.com/problems/unique-email-addresses/) | Easy | Normalize local parts and preserve domains | O(L) | O(L) |
| [930. Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum/) | Medium | Prefix-sum frequencies | O(n) | O(n) |
| [931. Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/) | Medium | One-row DP | O(n²) | O(n) |
| [932. Beautiful Array](https://leetcode.com/problems/beautiful-array/) | Medium | Recursive odd-even construction using iterative lists | O(n) | O(n) |
| [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Easy | Timestamp deque | O(1) amortized per ping | O(w) |
| [934. Shortest Bridge](https://leetcode.com/problems/shortest-bridge/) | Medium | Find first island, multisource BFS through water | O(n²) | O(n²) |
| [935. Knight Dialer](https://leetcode.com/problems/knight-dialer/) | Medium | Ten-state DP | O(n) | O(1) |
| [936. Stamping The Sequence](https://leetcode.com/problems/stamping-the-sequence/) | Hard | Reverse erasing with mismatch dependency counts | O(nm) | O(nm) |
| [937. Reorder Data in Log Files](https://leetcode.com/problems/reorder-data-in-log-files/) | Medium | Stable sort by log category, body, identifier | O(L log n) | O(L) |
| [938. Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | Easy | Iterative BST-pruned traversal | O(n) | O(h) |
| [939. Minimum Area Rectangle](https://leetcode.com/problems/minimum-area-rectangle/) | Medium | Pair y-coordinates on each x-column | O(n²) | O(n²) |
| [940. Distinct Subsequences II](https://leetcode.com/problems/distinct-subsequences-ii/) | Hard | Count subsequences and subtract repeated additions | O(n) | O(1) fixed alphabet |

v is the number of distinct numeric values, L the total text length, w the
number of recent timestamps, and h the tree height.

## Validation

[Local tests](../tests/test_batch_921_940.py) cover each problem. Eight
independent comparison methods cover triple enumeration, small abstract graph
models, binary cut points and partitions, all subarrays, explicit stamping,
rectangle diagonals, and distinct subsequence enumeration.
Official verdicts are tracked in [online verification](online-judge.md).

**Online status (2026-12-10): all 20 solutions are Accepted; 1,922/1,922 official testcases passed.**
