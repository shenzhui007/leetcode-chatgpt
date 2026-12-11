# Continuation: December 2026

The original repository contained 578 solutions at commit
`93ff7bb7e0ccfd8d776efbd25b0df64bbfcf454d` (2024-04-14).
This batch fills the nearby free gap #792 and continues with #801–820.
Problem [800](https://leetcode.com/problems/similar-rgb-color/) is skipped as
premium-only (the official description was not publicly readable, and a
[public problem index](https://github.com/amanv8060/Leetcode-Questions/blob/main/QUESTIONS.md)
marks it as premium).

The Python source was generated for these problems rather than copied from an
external solution repository. Every new source file follows the existing
number-title naming convention and can be pasted into the LeetCode Python 3
editor.

## Added solution catalog

Complexities below include auxiliary storage unless output storage is explicitly
mentioned. They describe the algorithms, not a measured online judge result.

| ID and official problem | Difficulty | Main approach | Time | Space |
| --- | --- | --- | --- | --- |
| [792. Number of Matching Subsequences](https://leetcode.com/problems/number-of-matching-subsequences/) | Medium | Character positions + binary search; count duplicate words | O(S + M log S) | O(S + W) |
| [801. Minimum Swaps To Make Sequences Increasing](https://leetcode.com/problems/minimum-swaps-to-make-sequences-increasing/) | Hard | Two-state DP for keep/swap | O(n) | O(1) |
| [802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium | Reverse edges and topological elimination | O(V + E) | O(V + E) |
| [803. Bricks Falling When Hit](https://leetcode.com/problems/bricks-falling-when-hit/) | Hard | Reverse hits, disjoint-set union, virtual roof | O((mn + h) α(mn)) | O(mn + h) |
| [804. Unique Morse Code Words](https://leetcode.com/problems/unique-morse-code-words/) | Easy | Encode words into a hash set | O(M) | O(M) |
| [805. Split Array With Same Average](https://leetcode.com/problems/split-array-with-same-average/) | Hard | Cardinality-indexed bitset subset-sum DP | O(n²S/b) word operations | O(nS/b) words |
| [806. Number of Lines To Write String](https://leetcode.com/problems/number-of-lines-to-write-string/) | Easy | Greedy line packing | O(n) | O(1) |
| [807. Max Increase to Keep City Skyline](https://leetcode.com/problems/max-increase-to-keep-city-skyline/) | Medium | Row and column maxima | O(n²) | O(n) |
| [808. Soup Servings](https://leetcode.com/problems/soup-servings/) | Medium | Memoized probability DP with a conservative cutoff | O(u²) | O(u²) |
| [809. Expressive Words](https://leetcode.com/problems/expressive-words/) | Medium | Compare runs of repeated characters | O(S + M) | O(S + L) |
| [810. Chalkboard XOR Game](https://leetcode.com/problems/chalkboard-xor-game/) | Hard | Initial XOR and parity invariant | O(n) | O(1) |
| [811. Subdomain Visit Count](https://leetcode.com/problems/subdomain-visit-count/) | Medium | Count domain suffixes | O(M) | O(M) |
| [812. Largest Triangle Area](https://leetcode.com/problems/largest-triangle-area/) | Easy | Enumerate point triples, cross product | O(n³) | O(n) |
| [813. Largest Sum of Averages](https://leetcode.com/problems/largest-sum-of-averages/) | Medium | Prefix sums and partition DP | O(kn²) | O(n) |
| [814. Binary Tree Pruning](https://leetcode.com/problems/binary-tree-pruning/) | Medium | Postorder traversal | O(n) | O(tree height) |
| [815. Bus Routes](https://leetcode.com/problems/bus-routes/) | Hard | BFS over stops; expand each bus route once | O(R) | O(R) |
| [816. Ambiguous Coordinates](https://leetcode.com/problems/ambiguous-coordinates/) | Medium | Enumerate splits and valid decimal locations | O(d⁴), including output strings | O(d⁴), including output strings |
| [817. Linked List Components](https://leetcode.com/problems/linked-list-components/) | Medium | Hash set and count run ends | O(n + W) | O(W) |
| [818. Race Car](https://leetcode.com/problems/race-car/) | Hard | DP for overshoot/undershoot choices | O(t log t) | O(t) |
| [819. Most Common Word](https://leetcode.com/problems/most-common-word/) | Easy | Lowercase tokenization and frequency counts | O(M) | O(M) |
| [820. Short Encoding of Words](https://leetcode.com/problems/short-encoding-of-words/) | Medium | Eliminate proper suffixes from the unique word set | O(WL²) | O(WL) |

Notation: S is the source-string length or total sum (for #805); M is total
input text length; W is number of words or selected values; L is maximum word
length; b is the effective number of bits per arbitrary-precision integer
word; h is number of hits; u is the number of 25 mL serving units (capped by
the cutoff); R is total route length; d is number of coordinate digits; t is
target distance. For #805, bitset size is at most the reachable sum range.

## Verification

- All 599 problem files compile; no duplicate problem IDs were found.
- All 36 unittest methods passed locally on Python 3.10.0, 3.12.9 and 3.14.10.
- All 21 new solutions have local tests for representative inputs and edge cases.
- Independent small-input comparisons cover #792, #801, #803, #805, #810,
  and #818. They compare with direct scanning, exhaustive swap enumeration,
  forward brick-fall simulation, exhaustive subsets, minimax and BFS respectively.
- The test suite also checks the catalog and five representative historical solutions.
- The GitHub Actions workflow is provided for future continuous checks; it has
  not been run on GitHub in this local checkout.
- **Update (2026-12-10): all 21 solutions in this batch received Accepted on LeetCode.** See [online verification](online-judge.md).

## Next batch

Continue from #821 using the same workflow. Review free gaps in earlier ranges
separately rather than assuming every absent number is premium. The backlog
command reports numeric gaps without making claims about them:
`python3 scripts/solutions.py missing 1 820`.
