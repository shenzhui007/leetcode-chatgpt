# Continuation: 821–840

All 20 problems in this batch were publicly readable on their official pages.
These are original AI-generated Python solutions, with local examples, edge
cases, and independent tests where useful.

| Problem | Difficulty | Main approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [821. Shortest Distance to a Character](https://leetcode.com/problems/shortest-distance-to-a-character/) | Easy | Two directional scans | O(n) | O(1), excluding output |
| [822. Card Flipping Game](https://leetcode.com/problems/card-flipping-game/) | Medium | Exclude equal-sided card values | O(n) | O(n) |
| [823. Binary Trees With Factors](https://leetcode.com/problems/binary-trees-with-factors/) | Medium | Sorted factor-pair DP | O(n²) | O(n) |
| [824. Goat Latin](https://leetcode.com/problems/goat-latin/) | Easy | Transform each word | O(n + w²) | O(n + w²) |
| [825. Friends Of Appropriate Ages](https://leetcode.com/problems/friends-of-appropriate-ages/) | Medium | Age histogram and prefix counts | O(n + 120) | O(120) |
| [826. Most Profit Assigning Work](https://leetcode.com/problems/most-profit-assigning-work/) | Medium | Sort jobs and workers, track prefix best | O(n log n + m log m) | O(n + m) |
| [827. Making A Large Island](https://leetcode.com/problems/making-a-large-island/) | Hard | Iterative component labeling | O(n²) | O(n²) |
| [828. Count Unique Characters of All Substrings of a Given String](https://leetcode.com/problems/count-unique-characters-of-all-substrings-of-a-given-string/) | Hard | Count each occurrence's contribution | O(n) | O(26) |
| [829. Consecutive Numbers Sum](https://leetcode.com/problems/consecutive-numbers-sum/) | Hard | Enumerate feasible sequence lengths | O(√n) | O(1) |
| [830. Positions of Large Groups](https://leetcode.com/problems/positions-of-large-groups/) | Easy | Scan repeated-character runs | O(n) | O(1), excluding output |
| [831. Masking Personal Information](https://leetcode.com/problems/masking-personal-information/) | Medium | Normalize and mask | O(n) | O(n) |
| [832. Flipping an Image](https://leetcode.com/problems/flipping-an-image/) | Easy | Reverse each row and invert bits | O(n²) | O(n²), including output |
| [833. Find And Replace in String](https://leetcode.com/problems/find-and-replace-in-string/) | Medium | Sort matching replacements on original indices | O(n + k log k + q) | O(n + k + q) |
| [834. Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) | Hard | Iterative rerooting DP | O(n) | O(n) |
| [835. Image Overlap](https://leetcode.com/problems/image-overlap/) | Medium | Count translations of one-bit pairs | O(n² + ab) | O(n²) |
| [836. Rectangle Overlap](https://leetcode.com/problems/rectangle-overlap/) | Easy | Strict interval intersection | O(1) | O(1) |
| [837. New 21 Game](https://leetcode.com/problems/new-21-game/) | Medium | Sliding-window probability DP | O(n) | O(n) |
| [838. Push Dominoes](https://leetcode.com/problems/push-dominoes/) | Medium | Process intervals between forces | O(n) | O(n) |
| [839. Similar String Groups](https://leetcode.com/problems/similar-string-groups/) | Hard | Pairwise similarity and DSU | O(n²L) | O(n) |
| [840. Magic Squares In Grid](https://leetcode.com/problems/magic-squares-in-grid/) | Medium | Check constant-sized windows | O(rc) | O(1) |

Notation: n is the principal input size; w is word count; m is worker count;
k is replacement count and q is the total source/target length; a,b are counts
of ones in the two images; L is word length; r,c are grid dimensions.

## Validation

The [batch tests](../tests/test_batch_821_840.py) include 20 problem-specific
test methods and six independent comparisons: all-pairs age checks, every
possible island flip, substring enumeration, BFS distances, direct probability
DP, and synchronous domino simulation. Stress cases include a 500×500 grid,
30,000-node path and 100,000-character strings.

Status (2026-12-10): all 20 solutions in this batch were submitted in Python3
and returned Accepted. See [online verification](online-judge.md).
