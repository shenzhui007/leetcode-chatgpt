# Continuation 2191–2200

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2191. Sort the Jumbled Numbers](https://leetcode.com/problems/sort-the-jumbled-numbers/) | Medium | Use mapped digit values as stable sort keys | O(nD+n log n) | O(n) |
| [2192. All Ancestors of a Node in a Directed Acyclic Graph](https://leetcode.com/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph/) | Medium | Propagate ancestor bitsets in topological order | O((n+m)ceil(n/w)+A ceil(n/w)) | O(n+m+n²/w) |
| [2193. Minimum Number of Moves to Make Palindrome](https://leetcode.com/problems/minimum-number-of-moves-to-make-palindrome/) | Hard | Greedily match the last character with its first available partner | O(n²) | O(n) |
| [2194. Cells in a Range on an Excel Sheet](https://leetcode.com/problems/cells-in-a-range-on-an-excel-sheet/) | Easy | Enumerate column letters then row digits | O(CR) | O(1) |
| [2195. Append K Integers With Minimal Sum](https://leetcode.com/problems/append-k-integers-with-minimal-sum/) | Medium | Take missing values in sorted gaps using arithmetic series | O(n log n) | O(n) |
| [2196. Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions/) | Medium | Link nodes by value and identify the unique node with no incoming edge | O(n) | O(n) |
| [2197. Replace Non-Coprime Numbers in Array](https://leetcode.com/problems/replace-non-coprime-numbers-in-array/) | Hard | Use a stack and repeatedly merge adjacent values with a shared factor | O(n log M) | O(1) |
| [2200. Find All K-Distant Indices in an Array](https://leetcode.com/problems/find-all-k-distant-indices-in-an-array/) | Easy | Append each new part of the sorted neighborhoods around key occurrences | O(n) | O(1) |

- [2198](https://leetcode.com/problems/number-of-single-divisor-triplets/) requires Premium.
- [2199](https://leetcode.com/problems/finding-the-topic-of-each-post/) requires Premium.

LeetCode accepted all eight Python3 solutions across 882 test cases.
