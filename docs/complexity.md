# Time and space complexity

[Progress](../README.md#progress) · [Topics](topics.md) · [Batch notes and tests](batches.md)

The batch notes include estimates for **1,960 of 1,960** solutions.
These estimates include qualitative descriptions. Follow the notes for each algorithm and its notation.

[0001-0100](#0001-0100) · [0101-0200](#0101-0200) · [0201-0300](#0201-0300) · [0301-0400](#0301-0400) · [0401-0500](#0401-0500) · [0501-0600](#0501-0600) · [0601-0700](#0601-0700) · [0701-0800](#0701-0800) · [0801-0900](#0801-0900) · [0901-1000](#0901-1000) · [1001-1100](#1001-1100) · [1101-1200](#1101-1200) · [1201-1300](#1201-1300) · [1301-1400](#1301-1400) · [1401-1500](#1401-1500) · [1501-1600](#1501-1600) · [1601-1700](#1601-1700) · [1701-1800](#1701-1800) · [1801-1900](#1801-1900) · [1901-2000](#1901-2000) · [2001-2100](#2001-2100) · [2101-2200](#2101-2200) · [2201-2300](#2201-2300) · [2301-2400](#2301-2400) · [2401-2500](#2401-2500) · [2501-2600](#2501-2600) · [2601-2700](#2601-2700)

## 0001-0100

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1. Two Sum](https://leetcode.com/problems/two-sum/) | `O(n)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | `O(max(m,n))` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | `O(n)` | `O(min(n,A))` | [Notes](legacy-0001-0100.md) |
| [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | `O(log(min(m,n)+2))` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | `O(n²)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [6. Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/) | `O(n² + r) worst case for r rows` | `O(n + r)` | [Notes](legacy-0001-0100.md) |
| [7. Reverse Integer](https://leetcode.com/problems/reverse-integer/) | `O(1) for 32-bit input` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [8. String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/) | `O(n²) worst case with growing integers` | `O(n) bits` | [Notes](legacy-0001-0100.md) |
| [9. Palindrome Number](https://leetcode.com/problems/palindrome-number/) | `O(d)` | `O(d)` | [Notes](legacy-0001-0100.md) |
| [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | `O(mn)` | `O(mn)` | [Notes](legacy-0001-0100.md) |
| [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [12. Integer to Roman](https://leetcode.com/problems/integer-to-roman/) | `O(1) for values up to 3999` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [13. Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | `O(n(L+1) log(n+1) + L²) including prefix copies` | `O(n + L)` | [Notes](legacy-0001-0100.md) |
| [15. 3Sum](https://leetcode.com/problems/3sum/) | `O(n²)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [16. 3Sum Closest](https://leetcode.com/problems/3sum-closest/) | `O(n²)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | `O(nR)` | `O(nR) for intermediate strings` | [Notes](legacy-0001-0100.md) |
| [18. 4Sum](https://leetcode.com/problems/4sum/) | `O(n³)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | `O(n)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | `O(m+n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | `O(nR)` | `O(n²) for live prefixes` | [Notes](legacy-0001-0100.md) |
| [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | `O(k + n log(k+1))` | `O(k)` | [Notes](legacy-0001-0100.md) |
| [24. Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [27. Remove Element](https://leetcode.com/problems/remove-element/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [28. Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | `O(mn) conservative search bound` | `O(1) for CPython search` | [Notes](legacy-0001-0100.md) |
| [29. Divide Two Integers](https://leetcode.com/problems/divide-two-integers/) | `O(log²(q+2)) for quotient magnitude q` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [30. Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/) | `O(nkL + kL)` | `O(k + L)` | [Notes](legacy-0001-0100.md) |
| [31. Next Permutation](https://leetcode.com/problems/next-permutation/) | `O(n log n) upper bound including fallback sort` | `O(n) for slices or sorting` | [Notes](legacy-0001-0100.md) |
| [32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | `O(n)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | `O(log(n+1))` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | `O(log(n+1) + k)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/) | `O(log(n+1))` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | `O(1) on a 9×9 board` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | `O(9^e) for e empty squares` | `O(e+1) stack` | [Notes](legacy-0001-0100.md) |
| [38. Count and Say](https://leetcode.com/problems/count-and-say/) | `O(nL²) upper bound for maximum term length L` | `O(L)` | [Notes](legacy-0001-0100.md) |
| [39. Combination Sum](https://leetcode.com/problems/combination-sum/) | `O(n log n + SD) for S calls of maximum depth D` | `O(n + D²) for sorting and copied paths` | [Notes](legacy-0001-0100.md) |
| [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | `O(n·2^n) upper bound` | `O(n²) for copied paths` | [Notes](legacy-0001-0100.md) |
| [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | `O(n)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [43. Multiply Strings](https://leetcode.com/problems/multiply-strings/) | `O(mn)` | `O(m+n)` | [Notes](legacy-0001-0100.md) |
| [44. Wildcard Matching](https://leetcode.com/problems/wildcard-matching/) | `O((m+1)(n+1))` | `O((m+1)(n+1))` | [Notes](legacy-0001-0100.md) |
| [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/) | `O(n + sum of jump limits)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [46. Permutations](https://leetcode.com/problems/permutations/) | `O(n·n!)` | `O(n²) for slices and paths` | [Notes](legacy-0001-0100.md) |
| [47. Permutations II](https://leetcode.com/problems/permutations-ii/) | `O(n·n!) worst case` | `O(n²) for slices and paths` | [Notes](legacy-0001-0100.md) |
| [48. Rotate Image](https://leetcode.com/problems/rotate-image/) | `O(n²)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | `O(n(L+1) log(L+2))` | `O(n(L+1))` | [Notes](legacy-0001-0100.md) |
| [50. Pow(x, n)](https://leetcode.com/problems/powx-n/) | `O(log(e+2))` | `O(log(e+2)) stack` | [Notes](legacy-0001-0100.md) |
| [51. N-Queens](https://leetcode.com/problems/n-queens/) | `O(n²·n!) upper bound` | `O(n²) board and stack` | [Notes](legacy-0001-0100.md) |
| [52. N-Queens II](https://leetcode.com/problems/n-queens-ii/) | `O(n²·n!) upper bound` | `O(n²) board and stack` | [Notes](legacy-0001-0100.md) |
| [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | `O(mn)` | `O(mn)` | [Notes](legacy-0001-0100.md) |
| [55. Jump Game](https://leetcode.com/problems/jump-game/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | `O(n log(n+1))` | `O(n) sort buffer` | [Notes](legacy-0001-0100.md) |
| [57. Insert Interval](https://leetcode.com/problems/insert-interval/) | `O(n)` | `O(n) for the two lists` | [Notes](legacy-0001-0100.md) |
| [58. Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [59. Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | `O(n²)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [60. Permutation Sequence](https://leetcode.com/problems/permutation-sequence/) | `O(n²) with bounded factorials` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [61. Rotate List](https://leetcode.com/problems/rotate-list/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [62. Unique Paths](https://leetcode.com/problems/unique-paths/) | `O(mn)` | `O(mn)` | [Notes](legacy-0001-0100.md) |
| [63. Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | `O(mn)` | `O(mn)` | [Notes](legacy-0001-0100.md) |
| [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | `O(mn)` | `O(mn)` | [Notes](legacy-0001-0100.md) |
| [65. Valid Number](https://leetcode.com/problems/valid-number/) | `O(n)` | `O(1) for this fixed pattern` | [Notes](legacy-0001-0100.md) |
| [66. Plus One](https://leetcode.com/problems/plus-one/) | `O(n²) with growing integers` | `O(n) for the integer and reversed digits` | [Notes](legacy-0001-0100.md) |
| [67. Add Binary](https://leetcode.com/problems/add-binary/) | `O(m+n) bit operations` | `O(m+n) bits` | [Notes](legacy-0001-0100.md) |
| [68. Text Justification](https://leetcode.com/problems/text-justification/) | `O(nW²) upper bound for n lines of width W with string copies` | `O(W) line buffer and slices` | [Notes](legacy-0001-0100.md) |
| [69. Sqrt(x)](https://leetcode.com/problems/sqrtx/) | `O(log(x+2))` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | `O(n)` | `O(n) cache and stack` | [Notes](legacy-0001-0100.md) |
| [71. Simplify Path](https://leetcode.com/problems/simplify-path/) | `O(n)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | `O((m+1)(n+1))` | `O(min(m,n)+1)` | [Notes](legacy-0001-0100.md) |
| [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | `O(mn)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | `O(log(mn+1))` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [75. Sort Colors](https://leetcode.com/problems/sort-colors/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | `O(m+n)` | `O(min(A,m)) for target length m` | [Notes](legacy-0001-0100.md) |
| [77. Combinations](https://leetcode.com/problems/combinations/) | `O((n+k²)R) upper bound for R combinations` | `O(n + kR) stack and partial lists` | [Notes](legacy-0001-0100.md) |
| [78. Subsets](https://leetcode.com/problems/subsets/) | `O(n·2^n)` | `O(n) stack beyond returned lists` | [Notes](legacy-0001-0100.md) |
| [79. Word Search](https://leetcode.com/problems/word-search/) | `O(mn·3^L) upper bound` | `O(min(mn,L)) stack` | [Notes](legacy-0001-0100.md) |
| [80. Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [81. Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) | `O(n) worst case` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [82. Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [83. Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | `O(n) total with amortized constant stack work` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [85. Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | `O(mn)` | `O(n) for n columns` | [Notes](legacy-0001-0100.md) |
| [86. Partition List](https://leetcode.com/problems/partition-list/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [87. Scramble String](https://leetcode.com/problems/scramble-string/) | `O(n⁴)` | `O(n³)` | [Notes](legacy-0001-0100.md) |
| [88. Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | `O(m+n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [89. Gray Code](https://leetcode.com/problems/gray-code/) | `O(2^n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [90. Subsets II](https://leetcode.com/problems/subsets-ii/) | `O(n·2^n) worst case` | `O(n) stack and sort buffer beyond returned lists` | [Notes](legacy-0001-0100.md) |
| [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | `O(n)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [92. Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [93. Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses/) | `O(n·3^n) upper bound` | `O(n²) suffix slices and path copies` | [Notes](legacy-0001-0100.md) |
| [94. Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | `O(n)` | `O(h) stack` | [Notes](legacy-0001-0100.md) |
| [95. Unique Binary Search Trees II](https://leetcode.com/problems/unique-binary-search-trees-ii/) | `O(nR) upper bound for R trees` | `O(n + R) stack and temporary lists` | [Notes](legacy-0001-0100.md) |
| [96. Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | `O(n²)` | `O(n)` | [Notes](legacy-0001-0100.md) |
| [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | `O((m+1)(n+1))` | `O((m+1)(n+1))` | [Notes](legacy-0001-0100.md) |
| [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | `O(n)` | `O(h) stack` | [Notes](legacy-0001-0100.md) |
| [99. Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | `O(n) amortized over all edges` | `O(1)` | [Notes](legacy-0001-0100.md) |
| [100. Same Tree](https://leetcode.com/problems/same-tree/) | `O(n) for n visited nodes` | `O(h) stack` | [Notes](legacy-0001-0100.md) |

## 0101-0200

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [101. Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | `O(n)` | `O(w) queue` | [Notes](legacy-0101-0200.md) |
| [103. Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | `O(n)` | `O(w) queue` | [Notes](legacy-0101-0200.md) |
| [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | `O(n) with each node pushed and popped at most once` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [106. Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | `O(n) with amortized constant stack work` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [107. Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/) | `O(n²) worst case for list shifts` | `O(w) queue` | [Notes](legacy-0101-0200.md) |
| [108. Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | `O(n log(n+1))` | `O(n) live slices and stack` | [Notes](legacy-0101-0200.md) |
| [109. Convert Sorted List to Binary Search Tree](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/) | `O(n log(n+1))` | `O(log(n+1)) stack` | [Notes](legacy-0101-0200.md) |
| [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | `O(nh) upper bound` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [111. Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [112. Path Sum](https://leetcode.com/problems/path-sum/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [113. Path Sum II](https://leetcode.com/problems/path-sum-ii/) | `O(n + Rh²) for R matching paths` | `O(h + Rh) stack and intermediate paths` | [Notes](legacy-0101-0200.md) |
| [114. Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | `O(n²) worst case` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [115. Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | `O((m+1)(n+1))` | `O((m+1)(n+1))` | [Notes](legacy-0101-0200.md) |
| [116. Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | `O(n)` | `O(w) queue and slices` | [Notes](legacy-0101-0200.md) |
| [117. Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/) | `O(nw) including list shifts` | `O(w) queue` | [Notes](legacy-0101-0200.md) |
| [118. Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | `O(n²) for n rows` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [119. Pascal's Triangle II](https://leetcode.com/problems/pascals-triangle-ii/) | `O(n²)` | `O(n) row copies` | [Notes](legacy-0101-0200.md) |
| [120. Triangle](https://leetcode.com/problems/triangle/) | `O(n²) for n rows` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [122. Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [123. Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) | `O(n)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | `O(n)` | `O(n) normalized and reversed strings` | [Notes](legacy-0101-0200.md) |
| [126. Word Ladder II](https://leetcode.com/problems/word-ladder-ii/) | `O(N·L²·26 + output size)` | `O(N·L + predecessor edges)` | [Notes](backfill-126-197.md) |
| [127. Word Ladder](https://leetcode.com/problems/word-ladder/) | `O(26nL²) including slices and hashing` | `O(nL) for generated words` | [Notes](legacy-0101-0200.md) |
| [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | `O(n) expected over all runs` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [129. Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | `O((mn)²) upper bound including front removals` | `O(mn)` | [Notes](legacy-0101-0200.md) |
| [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | `O(n·2^n) worst case` | `O(n) stack and current partition` | [Notes](legacy-0101-0200.md) |
| [132. Palindrome Partitioning II](https://leetcode.com/problems/palindrome-partitioning-ii/) | `O(n²)` | `O(n²)` | [Notes](legacy-0101-0200.md) |
| [133. Clone Graph](https://leetcode.com/problems/clone-graph/) | `O(V+E)` | `O(V) map and stack` | [Notes](legacy-0101-0200.md) |
| [134. Gas Station](https://leetcode.com/problems/gas-station/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [135. Candy](https://leetcode.com/problems/candy/) | `O(n)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [136. Single Number](https://leetcode.com/problems/single-number/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [137. Single Number II](https://leetcode.com/problems/single-number-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | `O(n)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [139. Word Break](https://leetcode.com/problems/word-break/) | `O(B + n³) including substring copies and hashing` | `O(n+B)` | [Notes](legacy-0101-0200.md) |
| [140. Word Break II](https://leetcode.com/problems/word-break-ii/) | `O(B + n³ + n·2^n) worst case` | `O(B + n·2^n) for stored prefix sentences` | [Notes](legacy-0101-0200.md) |
| [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [143. Reorder List](https://leetcode.com/problems/reorder-list/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [144. Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | `O(n)` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [145. Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | `O(n)` | `O(n) temporary traversal list` | [Notes](legacy-0101-0200.md) |
| [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | `O(k) worst case per get or put at capacity k` | `O(k)` | [Notes](legacy-0101-0200.md) |
| [147. Insertion Sort List](https://leetcode.com/problems/insertion-sort-list/) | `O(n²) worst case` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [148. Sort List](https://leetcode.com/problems/sort-list/) | `O(n log(n+1))` | `O(log(n+1)) stack` | [Notes](legacy-0101-0200.md) |
| [149. Max Points on a Line](https://leetcode.com/problems/max-points-on-a-line/) | `O(n²)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | `O(n)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [151. Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | `O(n)` | `O(n) words and reversed slice` | [Notes](legacy-0101-0200.md) |
| [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | `O(log(n+1))` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [154. Find Minimum in Rotated Sorted Array II](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [155. Min Stack](https://leetcode.com/problems/min-stack/) | `O(1) amortized per operation` | `O(n) for n stored items` | [Notes](legacy-0101-0200.md) |
| [160. Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | `O(m+n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [162. Find Peak Element](https://leetcode.com/problems/find-peak-element/) | `O(log(n+1))` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [164. Maximum Gap](https://leetcode.com/problems/maximum-gap/) | `O(nd) for d decimal digits` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [165. Compare Version Numbers](https://leetcode.com/problems/compare-version-numbers/) | `O(m+n)` | `O(m+n)` | [Notes](legacy-0101-0200.md) |
| [166. Fraction to Recurring Decimal](https://leetcode.com/problems/fraction-to-recurring-decimal/) | `O(d²) upper bound including string copies for d digits` | `O(d)` | [Notes](legacy-0101-0200.md) |
| [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [168. Excel Sheet Column Title](https://leetcode.com/problems/excel-sheet-column-title/) | `O(d²) for d letters` | `O(d) temporary strings` | [Notes](legacy-0101-0200.md) |
| [169. Majority Element](https://leetcode.com/problems/majority-element/) | `O(n)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [171. Excel Sheet Column Number](https://leetcode.com/problems/excel-sheet-column-number/) | `O(n)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [172. Factorial Trailing Zeroes](https://leetcode.com/problems/factorial-trailing-zeroes/) | `O(log(n+2))` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [173. Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | `O(h) initialization, O(1) amortized next, O(1) hasNext` | `O(h) stack` | [Notes](legacy-0101-0200.md) |
| [174. Dungeon Game](https://leetcode.com/problems/dungeon-game/) | `O(mn)` | `O(mn)` | [Notes](legacy-0101-0200.md) |
| [179. Largest Number](https://leetcode.com/problems/largest-number/) | `O(n log(n+1)) for bounded digit counts` | `O(n) sort and join buffers` | [Notes](legacy-0101-0200.md) |
| [187. Repeated DNA Sequences](https://leetcode.com/problems/repeated-dna-sequences/) | `O(n)` | `O(min(n,4^10))` | [Notes](legacy-0101-0200.md) |
| [188. Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) | `O((k+1)n) for DP, O(n) for unlimited trades` | `O((k+1)n) for DP, O(1) otherwise` | [Notes](legacy-0101-0200.md) |
| [189. Rotate Array](https://leetcode.com/problems/rotate-array/) | `O(n)` | `O(n) slices` | [Notes](legacy-0101-0200.md) |
| [190. Reverse Bits](https://leetcode.com/problems/reverse-bits/) | `O(1)` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | `O(d) for d bits, at most 32` | `O(1)` | [Notes](legacy-0101-0200.md) |
| [198. House Robber](https://leetcode.com/problems/house-robber/) | `O(n)` | `O(n)` | [Notes](legacy-0101-0200.md) |
| [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | `O(nw) including front removals from a list` | `O(w) queue` | [Notes](legacy-0101-0200.md) |
| [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) | `O(mn)` | `O(mn) stack` | [Notes](legacy-0101-0200.md) |

## 0201-0300

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [201. Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | `O(d) for d bits` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [202. Happy Number](https://leetcode.com/problems/happy-number/) | `O(d) for d digits under the 32-bit bound` | `O(d) digit strings` | [Notes](legacy-0201-0250.md) |
| [203. Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [204. Count Primes](https://leetcode.com/problems/count-primes/) | `O(n log log n)` | `O(n) sieve and slice buffers` | [Notes](legacy-0201-0250.md) |
| [205. Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | `O(n)` | `O(min(n,A))` | [Notes](legacy-0201-0250.md) |
| [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | `O(V+E)` | `O(V+E)` | [Notes](legacy-0201-0250.md) |
| [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | `O(L) per operation` | `O(B+1) trie` | [Notes](legacy-0201-0250.md) |
| [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | `O(V+E)` | `O(V+E)` | [Notes](legacy-0201-0250.md) |
| [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | `O(L) insert, O(L²·A^p) search including suffix copies` | `O(B + L²) trie, stack and slices` | [Notes](legacy-0201-0250.md) |
| [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | `O(B + mn·3^L) upper bound` | `O(B + L) trie and stack` | [Notes](legacy-0201-0250.md) |
| [213. House Robber II](https://leetcode.com/problems/house-robber-ii/) | `O(n)` | `O(n)` | [Notes](legacy-0201-0250.md) |
| [214. Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) | `O(n)` | `O(n)` | [Notes](legacy-0201-0250.md) |
| [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | `O(n) expected, O(n²) worst case` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [216. Combination Sum III](https://leetcode.com/problems/combination-sum-iii/) | `O(1) for the fixed nine digits` | `O(1) bounded depth and path copies` | [Notes](legacy-0201-0250.md) |
| [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | `O(n)` | `O(n)` | [Notes](legacy-0201-0250.md) |
| [218. The Skyline Problem](https://leetcode.com/problems/the-skyline-problem/) | `O(n²) worst case for removals and maxima` | `O(n)` | [Notes](legacy-0201-0250.md) |
| [219. Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | `O(n)` | `O(n)` | [Notes](legacy-0201-0250.md) |
| [220. Contains Duplicate III](https://leetcode.com/problems/contains-duplicate-iii/) | `O(n) expected` | `O(min(n,k+1))` | [Notes](legacy-0201-0250.md) |
| [221. Maximal Square](https://leetcode.com/problems/maximal-square/) | `O(mn)` | `O(mn)` | [Notes](legacy-0201-0250.md) |
| [222. Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | `O(log²(n+1))` | `O(log(n+1)) stack` | [Notes](legacy-0201-0250.md) |
| [223. Rectangle Area](https://leetcode.com/problems/rectangle-area/) | `O(1)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [224. Basic Calculator](https://leetcode.com/problems/basic-calculator/) | `O(n)` | `O(n) worst-case nesting` | [Notes](legacy-0201-0250.md) |
| [225. Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | `O(1) push and empty, O(n) pop and top` | `O(n) for n stored items` | [Notes](legacy-0201-0250.md) |
| [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | `O(n)` | `O(h) stack` | [Notes](legacy-0201-0250.md) |
| [227. Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | `O(n)` | `O(1) for two precedence levels without parentheses` | [Notes](legacy-0201-0250.md) |
| [228. Summary Ranges](https://leetcode.com/problems/summary-ranges/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [229. Majority Element II](https://leetcode.com/problems/majority-element-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | `O(n) worst case because ancestor calls continue` | `O(h) stack` | [Notes](legacy-0201-0250.md) |
| [231. Power of Two](https://leetcode.com/problems/power-of-two/) | `O(1)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | `O(1) amortized per operation, O(n) worst-case transfer` | `O(n) for n stored items` | [Notes](legacy-0201-0250.md) |
| [233. Number of Digit One](https://leetcode.com/problems/number-of-digit-one/) | `O(d) for d digits` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [234. Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [235. Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | `O(h)` | `O(h) stack` | [Notes](legacy-0201-0250.md) |
| [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | `O(n)` | `O(h) stack` | [Notes](legacy-0201-0250.md) |
| [237. Delete Node in a Linked List](https://leetcode.com/problems/delete-node-in-a-linked-list/) | `O(1)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | `O(n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | `O(n) total with amortized constant deque work` | `O(k)` | [Notes](legacy-0201-0250.md) |
| [240. Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | `O(m+n)` | `O(1)` | [Notes](legacy-0201-0250.md) |
| [241. Different Ways to Add Parentheses](https://leetcode.com/problems/different-ways-to-add-parentheses/) | `O(n⁴ + n²R) upper bound for n characters and R parenthesizations` | `O(n³ + n²R) upper bound for keys and cached lists` | [Notes](legacy-0201-0250.md) |
| [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) | `O(n)` | `O(min(n,A))` | [Notes](legacy-0201-0250.md) |
| [257. Binary Tree Paths](https://leetcode.com/problems/binary-tree-paths/) | `O(nh) with prefix copying` | `O(h²) for prefixes on the stack` | [Notes](legacy-0251-0300.md) |
| [258. Add Digits](https://leetcode.com/problems/add-digits/) | `O(d) for d initial digits` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [260. Single Number III](https://leetcode.com/problems/single-number-iii/) | `O(n) for fixed-width values` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [263. Ugly Number](https://leetcode.com/problems/ugly-number/) | `O(log(n + 1)) for positive n` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [264. Ugly Number II](https://leetcode.com/problems/ugly-number-ii/) | `O(n)` | `O(n)` | [Notes](legacy-0251-0300.md) |
| [268. Missing Number](https://leetcode.com/problems/missing-number/) | `O(n)` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [273. Integer to English Words](https://leetcode.com/problems/integer-to-english-words/) | `O(1) for 32-bit inputs` | `O(1) bounded depth` | [Notes](legacy-0251-0300.md) |
| [274. H-Index](https://leetcode.com/problems/h-index/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0251-0300.md) |
| [275. H-Index II](https://leetcode.com/problems/h-index-ii/) | `O(log n)` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [278. First Bad Version](https://leetcode.com/problems/first-bad-version/) | `O(log n) API calls` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [279. Perfect Squares](https://leetcode.com/problems/perfect-squares/) | `O(n√n)` | `O(n)` | [Notes](legacy-0251-0300.md) |
| [282. Expression Add Operators](https://leetcode.com/problems/expression-add-operators/) | `O(n · 4ⁿ) with slicing and string copies` | `O(n²) for paths on the stack` | [Notes](legacy-0251-0300.md) |
| [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | `O(n)` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [284. Peeking Iterator](https://leetcode.com/problems/peeking-iterator/) | `O(1) iterator calls per operation` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | `O(n)` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [289. Game of Life](https://leetcode.com/problems/game-of-life/) | `O(mn)` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [290. Word Pattern](https://leetcode.com/problems/word-pattern/) | `O(n + m) for pattern and text lengths` | `O(m) including split words` | [Notes](legacy-0251-0300.md) |
| [292. Nim Game](https://leetcode.com/problems/nim-game/) | `O(1)` | `O(1)` | [Notes](legacy-0251-0300.md) |
| [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | `O(log n) insert, O(1) median` | `O(n)` | [Notes](legacy-0251-0300.md) |
| [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | `O(n) each way` | `O(n) for tokens and stack` | [Notes](legacy-0251-0300.md) |
| [299. Bulls and Cows](https://leetcode.com/problems/bulls-and-cows/) | `O(n)` | `O(1) for decimal digits` | [Notes](legacy-0251-0300.md) |
| [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | `O(n²)` | `O(n)` | [Notes](legacy-0251-0300.md) |

## 0301-0400

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [301. Remove Invalid Parentheses](https://leetcode.com/problems/remove-invalid-parentheses/) | `O(n² · 2ᵖ) with p parentheses and sliced candidates` | `O(n · 2ᵖ)` | [Notes](legacy-0301-0400.md) |
| [303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | `O(n) build, O(1) query` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [304. Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | `O(mn) build, O(1) query` | `O(mn)` | [Notes](legacy-0301-0400.md) |
| [306. Additive Number](https://leetcode.com/problems/additive-number/) | `O(n⁴) upper bound with repeated digit slices` | `O(n) for recursion and digits` | [Notes](legacy-0301-0400.md) |
| [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | `O(n) build, O(log n) update or query` | `O(n) tree and O(log n) stack` | [Notes](legacy-0301-0400.md) |
| [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | `O(n)` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [310. Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | `O(n) for n vertices` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [312. Burst Balloons](https://leetcode.com/problems/burst-balloons/) | `O(n³)` | `O(n²)` | [Notes](legacy-0301-0400.md) |
| [313. Super Ugly Number](https://leetcode.com/problems/super-ugly-number/) | `O(nk) for k primes` | `O(n + k)` | [Notes](legacy-0301-0400.md) |
| [315. Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | `O(n log n)` | `O(u) for u distinct values` | [Notes](legacy-0301-0400.md) |
| [316. Remove Duplicate Letters](https://leetcode.com/problems/remove-duplicate-letters/) | `O(n) total, O(1) amortized per character` | `O(A)` | [Notes](legacy-0301-0400.md) |
| [318. Maximum Product of Word Lengths](https://leetcode.com/problems/maximum-product-of-word-lengths/) | `O(S + n²) for n words` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [319. Bulb Switcher](https://leetcode.com/problems/bulb-switcher/) | `O(1)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [321. Create Maximum Number](https://leetcode.com/problems/create-maximum-number/) | `O(s(m + n + k²)) with list comparisons and front pops` | `O(k)` | [Notes](legacy-0301-0400.md) |
| [322. Coin Change](https://leetcode.com/problems/coin-change/) | `O(nt) for n coins and target t` | `O(t)` | [Notes](legacy-0301-0400.md) |
| [324. Wiggle Sort II](https://leetcode.com/problems/wiggle-sort-ii/) | `O(n log n)` | `O(n) for sorting and slices` | [Notes](legacy-0301-0400.md) |
| [326. Power of Three](https://leetcode.com/problems/power-of-three/) | `O(log n) for positive n` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [327. Count of Range Sum](https://leetcode.com/problems/count-of-range-sum/) | `O(n log n)` | `O(n) including slices and recursion` | [Notes](legacy-0301-0400.md) |
| [328. Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [329. Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | `O(mn)` | `O(mn)` | [Notes](legacy-0301-0400.md) |
| [330. Patching Array](https://leetcode.com/problems/patching-array/) | `O(m + log n) for m numbers and limit n` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [331. Verify Preorder Serialization of a Binary Tree](https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree/) | `O(n)` | `O(n) for tokens` | [Notes](legacy-0301-0400.md) |
| [332. Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | `O(n log n) for n tickets` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [334. Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [335. Self Crossing](https://leetcode.com/problems/self-crossing/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [336. Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | `O(n + SL) with slicing and reversal across n words` | `O(n + S) for reversed words` | [Notes](legacy-0301-0400.md) |
| [337. House Robber III](https://leetcode.com/problems/house-robber-iii/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0301-0400.md) |
| [338. Counting Bits](https://leetcode.com/problems/counting-bits/) | `O(n)` | `O(1) beyond the result` | [Notes](legacy-0301-0400.md) |
| [341. Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator/) | `O(n + q) total for n nested entries and q calls` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [342. Power of Four](https://leetcode.com/problems/power-of-four/) | `O(log n) for positive n` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [343. Integer Break](https://leetcode.com/problems/integer-break/) | `O(log n) arithmetic operations for exponentiation` | `O(1) for bounded inputs` | [Notes](legacy-0301-0400.md) |
| [344. Reverse String](https://leetcode.com/problems/reverse-string/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [345. Reverse Vowels of a String](https://leetcode.com/problems/reverse-vowels-of-a-string/) | `O(n)` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | `O(n + u log(k + 1)) for u distinct values` | `O(u)` | [Notes](legacy-0301-0400.md) |
| [349. Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | `O(m + n)` | `O(m + n)` | [Notes](legacy-0301-0400.md) |
| [350. Intersection of Two Arrays II](https://leetcode.com/problems/intersection-of-two-arrays-ii/) | `O(m + n)` | `O(m + n) including temporary lists` | [Notes](legacy-0301-0400.md) |
| [352. Data Stream as Disjoint Intervals](https://leetcode.com/problems/data-stream-as-disjoint-intervals/) | `O(k) add for k intervals, O(1) return by reference` | `O(k)` | [Notes](legacy-0301-0400.md) |
| [354. Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | `O(n log n)` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [355. Design Twitter](https://leetcode.com/problems/design-twitter/) | `O(f log f + 10 log f) feed; O(1) posting` | `O(posts + follows)` | [Notes](backfill-298-439.md) |
| [357. Count Numbers with Unique Digits](https://leetcode.com/problems/count-numbers-with-unique-digits/) | `O(min(n, 10))` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [363. Max Sum of Rectangle No Larger Than K](https://leetcode.com/problems/max-sum-of-rectangle-no-larger-than-k/) | `O(m²n²) worst case with linear list insertions` | `O(m) for m rows` | [Notes](legacy-0301-0400.md) |
| [365. Water and Jug Problem](https://leetcode.com/problems/water-and-jug-problem/) | `O(log(min(a, b) + 1)) for capacities a and b` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [367. Valid Perfect Square](https://leetcode.com/problems/valid-perfect-square/) | `O(log n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [368. Largest Divisible Subset](https://leetcode.com/problems/largest-divisible-subset/) | `O(n²)` | `O(n) including the reversed slice` | [Notes](legacy-0301-0400.md) |
| [371. Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | `O(1) for 32 bits` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [372. Super Pow](https://leetcode.com/problems/super-pow/) | `O(d) for d exponent digits` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [373. Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | `O(min(m, k) · min(n, k) · log(k + 1)) upper bound` | `O(k)` | [Notes](legacy-0301-0400.md) |
| [374. Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower/) | `O(log n) API calls` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [375. Guess Number Higher or Lower II](https://leetcode.com/problems/guess-number-higher-or-lower-ii/) | `O(n³)` | `O(n²)` | [Notes](legacy-0301-0400.md) |
| [376. Wiggle Subsequence](https://leetcode.com/problems/wiggle-subsequence/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | `O(nt) for n choices and target t` | `O(t)` | [Notes](legacy-0301-0400.md) |
| [378. Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | `O(n log(R + 1)) for side n and value range R` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [380. Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | `O(1) expected amortized per operation` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [381. Insert Delete GetRandom O(1) - Duplicates allowed](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/) | `O(1) expected amortized per operation` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [382. Linked List Random Node](https://leetcode.com/problems/linked-list-random-node/) | `O(n) build and O(n) expected per draw` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [383. Ransom Note](https://leetcode.com/problems/ransom-note/) | `O(m + n)` | `O(A)` | [Notes](legacy-0301-0400.md) |
| [384. Shuffle an Array](https://leetcode.com/problems/shuffle-an-array/) | `O(n) build, reset or shuffle` | `O(n) for the working copy` | [Notes](legacy-0301-0400.md) |
| [385. Mini Parser](https://leetcode.com/problems/mini-parser/) | `O(n) with bounded integers` | `O(h + d) for nesting depth h and longest token d` | [Notes](legacy-0301-0400.md) |
| [386. Lexicographical Numbers](https://leetcode.com/problems/lexicographical-numbers/) | `O(n) total, O(1) amortized per number` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [387. First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | `O(n)` | `O(A)` | [Notes](legacy-0301-0400.md) |
| [388. Longest Absolute File Path](https://leetcode.com/problems/longest-absolute-file-path/) | `O(n)` | `O(n) for split lines and stack` | [Notes](legacy-0301-0400.md) |
| [389. Find the Difference](https://leetcode.com/problems/find-the-difference/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [390. Elimination Game](https://leetcode.com/problems/elimination-game/) | `O(log n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [391. Perfect Rectangle](https://leetcode.com/problems/perfect-rectangle/) | `O(n)` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [392. Is Subsequence](https://leetcode.com/problems/is-subsequence/) | `O(n) for text length n` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [393. UTF-8 Validation](https://leetcode.com/problems/utf-8-validation/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [394. Decode String](https://leetcode.com/problems/decode-string/) | `O(n + C) for C characters copied during expansion` | `O(n + D) for stack and decoded length D` | [Notes](legacy-0301-0400.md) |
| [395. Longest Substring with At Least K Repeating Characters](https://leetcode.com/problems/longest-substring-with-at-least-k-repeating-characters/) | `O(An)` | `O(A)` | [Notes](legacy-0301-0400.md) |
| [396. Rotate Function](https://leetcode.com/problems/rotate-function/) | `O(n)` | `O(1)` | [Notes](legacy-0301-0400.md) |
| [397. Integer Replacement](https://leetcode.com/problems/integer-replacement/) | `O(n) upper bound without memoization` | `O(log n) recursion` | [Notes](legacy-0301-0400.md) |
| [398. Random Pick Index](https://leetcode.com/problems/random-pick-index/) | `O(n) build, O(1) expected per draw` | `O(n)` | [Notes](legacy-0301-0400.md) |
| [399. Evaluate Division](https://leetcode.com/problems/evaluate-division/) | `O(e + q(v + e))` | `O(v + e) including recursion` | [Notes](legacy-0301-0400.md) |
| [400. Nth Digit](https://leetcode.com/problems/nth-digit/) | `O(log n)` | `O(log n) for decimal digits` | [Notes](legacy-0301-0400.md) |

## 0401-0500

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [401. Binary Watch](https://leetcode.com/problems/binary-watch/) | `O(1)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [402. Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | `O(n) total, O(1) amortized per digit` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [403. Frog Jump](https://leetcode.com/problems/frog-jump/) | `O(n²)` | `O(n²)` | [Notes](legacy-0401-0500.md) |
| [404. Sum of Left Leaves](https://leetcode.com/problems/sum-of-left-leaves/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0401-0500.md) |
| [405. Convert a Number to Hexadecimal](https://leetcode.com/problems/convert-a-number-to-hexadecimal/) | `O(1) for 32 bits` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [406. Queue Reconstruction by Height](https://leetcode.com/problems/queue-reconstruction-by-height/) | `O(n²) for list insertions` | `O(n) for sorting` | [Notes](legacy-0401-0500.md) |
| [407. Trapping Rain Water II](https://leetcode.com/problems/trapping-rain-water-ii/) | `O(mn log(mn))` | `O(mn)` | [Notes](legacy-0401-0500.md) |
| [409. Longest Palindrome](https://leetcode.com/problems/longest-palindrome/) | `O(n)` | `O(A)` | [Notes](legacy-0401-0500.md) |
| [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | `O(n log(T + 2)) for total sum T` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [412. Fizz Buzz](https://leetcode.com/problems/fizz-buzz/) | `O(n log(n + 1)) including decimal output` | `O(1) beyond the result` | [Notes](legacy-0401-0500.md) |
| [413. Arithmetic Slices](https://leetcode.com/problems/arithmetic-slices/) | `O(n²)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [414. Third Maximum Number](https://leetcode.com/problems/third-maximum-number/) | `O(n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [415. Add Strings](https://leetcode.com/problems/add-strings/) | `O(m + n)` | `O(m + n) including the reversed slice` | [Notes](legacy-0401-0500.md) |
| [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | `O(nT) for total sum T` | `O(T)` | [Notes](legacy-0401-0500.md) |
| [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | `O(mn)` | `O(mn)` | [Notes](legacy-0401-0500.md) |
| [419. Battleships in a Board](https://leetcode.com/problems/battleships-in-a-board/) | `O(mn)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [420. Strong Password Checker](https://leetcode.com/problems/strong-password-checker/) | `O(n)` | `O(n)` | [Notes](backfill-298-439.md) |
| [421. Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | `O(n) for 32 bits` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [423. Reconstruct Original Digits from English](https://leetcode.com/problems/reconstruct-original-digits-from-english/) | `O(n)` | `O(n) for temporary digit strings` | [Notes](legacy-0401-0500.md) |
| [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | `O(n)` | `O(1) for 26 letters` | [Notes](legacy-0401-0500.md) |
| [427. Construct Quad Tree](https://leetcode.com/problems/construct-quad-tree/) | `O(n² log n) for side n` | `O(n²) for copied grids and O(log n) stack` | [Notes](legacy-0401-0500.md) |
| [429. N-ary Tree Level Order Traversal](https://leetcode.com/problems/n-ary-tree-level-order-traversal/) | `O(n)` | `O(w) for maximum width w` | [Notes](legacy-0401-0500.md) |
| [430. Flatten a Multilevel Doubly Linked List](https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/) | `O(n²) worst case for repeated tail scans` | `O(h) for nesting depth h` | [Notes](legacy-0401-0500.md) |
| [432. All O`one Data Structure](https://leetcode.com/problems/all-oone-data-structure/) | `O(1) average per operation` | `O(n)` | [Notes](backfill-298-439.md) |
| [433. Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation/) | `O(n²) for n fixed-length genes` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [434. Number of Segments in a String](https://leetcode.com/problems/number-of-segments-in-a-string/) | `O(n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0401-0500.md) |
| [436. Find Right Interval](https://leetcode.com/problems/find-right-interval/) | `O(n log n)` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [437. Path Sum III](https://leetcode.com/problems/path-sum-iii/) | `O(n)` | `O(n) retained keys and O(h) recursion` | [Notes](legacy-0401-0500.md) |
| [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | `O(m + n) for the fixed alphabet` | `O(m) including the initial slice for pattern length m` | [Notes](legacy-0401-0500.md) |
| [440. K-th Smallest in Lexicographical Order](https://leetcode.com/problems/k-th-smallest-in-lexicographical-order/) | `O(log² n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [441. Arranging Coins](https://leetcode.com/problems/arranging-coins/) | `O(log n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [442. Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | `O(n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [443. String Compression](https://leetcode.com/problems/string-compression/) | `O(n)` | `O(log n) for count digits` | [Notes](legacy-0401-0500.md) |
| [445. Add Two Numbers II](https://leetcode.com/problems/add-two-numbers-ii/) | `O(m + n)` | `O(1) beyond the result` | [Notes](legacy-0401-0500.md) |
| [446. Arithmetic Slices II - Subsequence](https://leetcode.com/problems/arithmetic-slices-ii-subsequence/) | `O(n²)` | `O(n²)` | [Notes](legacy-0401-0500.md) |
| [447. Number of Boomerangs](https://leetcode.com/problems/number-of-boomerangs/) | `O(n²)` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [448. Find All Numbers Disappeared in an Array](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) | `O(n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [449. Serialize and Deserialize BST](https://leetcode.com/problems/serialize-and-deserialize-bst/) | `O(n) each way` | `O(n) for tokens and stack` | [Notes](legacy-0401-0500.md) |
| [450. Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | `O(h)` | `O(h) recursion` | [Notes](legacy-0401-0500.md) |
| [451. Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | `O(n) for a fixed alphanumeric alphabet` | `O(n) for temporary strings` | [Notes](legacy-0401-0500.md) |
| [452. Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0401-0500.md) |
| [453. Minimum Moves to Equal Array Elements](https://leetcode.com/problems/minimum-moves-to-equal-array-elements/) | `O(n)` | `O(n) for the list of differences` | [Notes](legacy-0401-0500.md) |
| [454. 4Sum II](https://leetcode.com/problems/4sum-ii/) | `O(n²)` | `O(n²)` | [Notes](legacy-0401-0500.md) |
| [455. Assign Cookies](https://leetcode.com/problems/assign-cookies/) | `O(m log m + n log n)` | `O(m + n) for sorting` | [Notes](legacy-0401-0500.md) |
| [456. 132 Pattern](https://leetcode.com/problems/132-pattern/) | `O(n) total, O(1) amortized per item` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [457. Circular Array Loop](https://leetcode.com/problems/circular-array-loop/) | `O(n) total, O(1) amortized per start` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [458. Poor Pigs](https://leetcode.com/problems/poor-pigs/) | `O(p + 1) exponentiations for answer p` | `O(1) for bounded inputs` | [Notes](legacy-0401-0500.md) |
| [459. Repeated Substring Pattern](https://leetcode.com/problems/repeated-substring-pattern/) | `O(nd) for d divisors of n` | `O(n) for slices and repetitions` | [Notes](legacy-0401-0500.md) |
| [460. LFU Cache](https://leetcode.com/problems/lfu-cache/) | `O(1) expected amortized per operation` | `O(c) for capacity c` | [Notes](legacy-0401-0500.md) |
| [461. Hamming Distance](https://leetcode.com/problems/hamming-distance/) | `O(b) for b bits` | `O(b)` | [Notes](legacy-0401-0500.md) |
| [462. Minimum Moves to Equal Array Elements II](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0401-0500.md) |
| [463. Island Perimeter](https://leetcode.com/problems/island-perimeter/) | `O(mn)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [464. Can I Win](https://leetcode.com/problems/can-i-win/) | `O(n · 2ⁿ) for n choices` | `O(2ⁿ) memo and O(n) recursion` | [Notes](legacy-0401-0500.md) |
| [466. Count The Repetitions](https://leetcode.com/problems/count-the-repetitions/) | `O(\|s1\|·\|s2\|)` | `O(\|s2\|)` | [Notes](backfill-444-596.md) |
| [467. Unique Substrings in Wraparound String](https://leetcode.com/problems/unique-substrings-in-wraparound-string/) | `O(n)` | `O(1) for 26 letters` | [Notes](legacy-0401-0500.md) |
| [468. Validate IP Address](https://leetcode.com/problems/validate-ip-address/) | `O(n)` | `O(n) for split fields` | [Notes](legacy-0401-0500.md) |
| [470. Implement Rand10() Using Rand7()](https://leetcode.com/problems/implement-rand10-using-rand7/) | `O(1) expected, unbounded worst case` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [472. Concatenated Words](https://leetcode.com/problems/concatenated-words/) | `O(SL²) upper bound with slicing and hashing` | `O(n + L) for n word references and a prefix table` | [Notes](legacy-0401-0500.md) |
| [473. Matchsticks to Square](https://leetcode.com/problems/matchsticks-to-square/) | `O(4ⁿ) upper bound` | `O(n) for sorting and recursion` | [Notes](legacy-0401-0500.md) |
| [474. Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/) | `O(S + kmn) for k strings` | `O(mn)` | [Notes](legacy-0401-0500.md) |
| [475. Heaters](https://leetcode.com/problems/heaters/) | `O(m log m + n log n)` | `O(m + n) for sorting` | [Notes](legacy-0401-0500.md) |
| [476. Number Complement](https://leetcode.com/problems/number-complement/) | `O(b) for b bits` | `O(b) for binary strings` | [Notes](legacy-0401-0500.md) |
| [477. Total Hamming Distance](https://leetcode.com/problems/total-hamming-distance/) | `O(n) for 32 bits` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [478. Generate Random Point in a Circle](https://leetcode.com/problems/generate-random-point-in-a-circle/) | `O(1) per point` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [479. Largest Palindrome Product](https://leetcode.com/problems/largest-palindrome-product/) | `O(10²ⁿ) divisibility tests as an upper bound` | `O(n) for decimal strings` | [Notes](legacy-0401-0500.md) |
| [480. Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | `O(k log k + (n − k)k) for window size k` | `O(k) including initial slice` | [Notes](legacy-0401-0500.md) |
| [481. Magical String](https://leetcode.com/problems/magical-string/) | `O(n)` | `O(n) including the final slice` | [Notes](legacy-0401-0500.md) |
| [482. License Key Formatting](https://leetcode.com/problems/license-key-formatting/) | `O(n)` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [483. Smallest Good Base](https://leetcode.com/problems/smallest-good-base/) | `O(log N) power checks for numeric value N` | `O(1) for bounded integers` | [Notes](legacy-0401-0500.md) |
| [485. Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) | `O(n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [486. Predict the Winner](https://leetcode.com/problems/predict-the-winner/) | `O(n²)` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [488. Zuma Game](https://leetcode.com/problems/zuma-game/) | `Exponential in hand size` | `State cache` | [Notes](backfill-444-596.md) |
| [491. Non-decreasing Subsequences](https://leetcode.com/problems/non-decreasing-subsequences/) | `O(n · 2ⁿ) including path and suffix copies` | `O(n²) for live slices, sets and recursion` | [Notes](legacy-0401-0500.md) |
| [492. Construct the Rectangle](https://leetcode.com/problems/construct-the-rectangle/) | `O(√a) for area a` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [493. Reverse Pairs](https://leetcode.com/problems/reverse-pairs/) | `O(n log n) with Python's adaptive merge sort` | `O(n) for slices and O(log n) recursion` | [Notes](legacy-0401-0500.md) |
| [494. Target Sum](https://leetcode.com/problems/target-sum/) | `O(n(T + 1)) for total sum T` | `O(n(T + 1)) including recursion` | [Notes](legacy-0401-0500.md) |
| [495. Teemo Attacking](https://leetcode.com/problems/teemo-attacking/) | `O(n)` | `O(1)` | [Notes](legacy-0401-0500.md) |
| [496. Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | `O(n + m) total for n stack entries and m queries` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [497. Random Point in Non-overlapping Rectangles](https://leetcode.com/problems/random-point-in-non-overlapping-rectangles/) | `O(n) build, O(log n) expected per draw` | `O(n)` | [Notes](legacy-0401-0500.md) |
| [498. Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | `O(mn)` | `O(min(m, n)) including reversed slices` | [Notes](legacy-0401-0500.md) |
| [500. Keyboard Row](https://leetcode.com/problems/keyboard-row/) | `O(S)` | `O(L) for the lowercase copy` | [Notes](legacy-0401-0500.md) |

## 0501-0600

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [501. Find Mode in Binary Search Tree](https://leetcode.com/problems/find-mode-in-binary-search-tree/) | `O(n)` | `O(u + h) for counts and recursion` | [Notes](legacy-0501-0600.md) |
| [502. IPO](https://leetcode.com/problems/ipo/) | `O(n log n)` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | `O(n) amortized` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [504. Base 7](https://leetcode.com/problems/base-7/) | `O(d²) for d digits copied` | `O(d)` | [Notes](legacy-0501-0600.md) |
| [506. Relative Ranks](https://leetcode.com/problems/relative-ranks/) | `O(n log n)` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [507. Perfect Number](https://leetcode.com/problems/perfect-number/) | `O(√n)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [508. Most Frequent Subtree Sum](https://leetcode.com/problems/most-frequent-subtree-sum/) | `O(n)` | `O(n) including recursion` | [Notes](legacy-0501-0600.md) |
| [509. Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | `O(φⁿ) for the golden ratio φ` | `O(n) recursion` | [Notes](legacy-0501-0600.md) |
| [513. Find Bottom Left Tree Value](https://leetcode.com/problems/find-bottom-left-tree-value/) | `O(n)` | `O(w)` | [Notes](legacy-0501-0600.md) |
| [514. Freedom Trail](https://leetcode.com/problems/freedom-trail/) | `O(kr²)` | `O(kr) including recursion` | [Notes](legacy-0501-0600.md) |
| [515. Find Largest Value in Each Tree Row](https://leetcode.com/problems/find-largest-value-in-each-tree-row/) | `O(n)` | `O(w)` | [Notes](legacy-0501-0600.md) |
| [516. Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) | `O(n²)` | `O(n²)` | [Notes](legacy-0501-0600.md) |
| [517. Super Washing Machines](https://leetcode.com/problems/super-washing-machines/) | `O(n)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | `O(n(A + 1)) for amount A` | `O(A + 1)` | [Notes](legacy-0501-0600.md) |
| [519. Random Flip Matrix](https://leetcode.com/problems/random-flip-matrix/) | `O(1) expected per flip` | `O(number of flips)` | [Notes](backfill-444-596.md) |
| [520. Detect Capital](https://leetcode.com/problems/detect-capital/) | `O(n)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [521. Longest Uncommon Subsequence I](https://leetcode.com/problems/longest-uncommon-subsequence-i/) | `O(min(m, n))` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [522. Longest Uncommon Subsequence II](https://leetcode.com/problems/longest-uncommon-subsequence-ii/) | `O(n²L)` | `O(n) for sorting` | [Notes](legacy-0501-0600.md) |
| [523. Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | `O(n)` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [524. Longest Word in Dictionary through Deleting](https://leetcode.com/problems/longest-word-in-dictionary-through-deleting/) | `O(kn)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [525. Contiguous Array](https://leetcode.com/problems/contiguous-array/) | `O(n)` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [526. Beautiful Arrangement](https://leetcode.com/problems/beautiful-arrangement/) | `O(n!) upper bound` | `O(n) including recursion` | [Notes](legacy-0501-0600.md) |
| [528. Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight/) | `O(n) build, O(log n) per pick` | `O(n) stored, O(1) per pick` | [Notes](legacy-0501-0600.md) |
| [529. Minesweeper](https://leetcode.com/problems/minesweeper/) | `O(mn)` | `O(mn)` | [Notes](legacy-0501-0600.md) |
| [530. Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0501-0600.md) |
| [532. K-diff Pairs in an Array](https://leetcode.com/problems/k-diff-pairs-in-an-array/) | `O(n)` | `O(u)` | [Notes](legacy-0501-0600.md) |
| [535. Encode and Decode TinyURL](https://leetcode.com/problems/encode-and-decode-tinyurl/) | `O(L) expected to encode with sparse codes, O(1) to decode` | `O(u) map entries plus retained URLs` | [Notes](legacy-0501-0600.md) |
| [537. Complex Number Multiplication](https://leetcode.com/problems/complex-number-multiplication/) | `O(1) bounded inputs` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [538. Convert BST to Greater Tree](https://leetcode.com/problems/convert-bst-to-greater-tree/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0501-0600.md) |
| [539. Minimum Time Difference](https://leetcode.com/problems/minimum-time-difference/) | `O(n log n)` | `O(n) including slices` | [Notes](legacy-0501-0600.md) |
| [540. Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | `O(log n)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [541. Reverse String II](https://leetcode.com/problems/reverse-string-ii/) | `O(n)` | `O(n) including slices` | [Notes](legacy-0501-0600.md) |
| [542. 01 Matrix](https://leetcode.com/problems/01-matrix/) | `O(mn)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0501-0600.md) |
| [546. Remove Boxes](https://leetcode.com/problems/remove-boxes/) | `O(n⁴)` | `O(n³) including recursion` | [Notes](legacy-0501-0600.md) |
| [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | `O(n²)` | `O(n) including recursion` | [Notes](legacy-0501-0600.md) |
| [551. Student Attendance Record I](https://leetcode.com/problems/student-attendance-record-i/) | `O(n)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [552. Student Attendance Record II](https://leetcode.com/problems/student-attendance-record-ii/) | `O(n)` | `O(1)` | [Notes](backfill-444-596.md) |
| [553. Optimal Division](https://leetcode.com/problems/optimal-division/) | `O(n) for bounded numbers` | `O(n) strings and slice` | [Notes](legacy-0501-0600.md) |
| [554. Brick Wall](https://leetcode.com/problems/brick-wall/) | `O(B)` | `O(B) including row slices` | [Notes](legacy-0501-0600.md) |
| [556. Next Greater Element III](https://leetcode.com/problems/next-greater-element-iii/) | `O(d) for d digits` | `O(d) including suffix slice` | [Notes](legacy-0501-0600.md) |
| [557. Reverse Words in a String III](https://leetcode.com/problems/reverse-words-in-a-string-iii/) | `O(n)` | `O(n) including slices` | [Notes](legacy-0501-0600.md) |
| [558. Logical OR of Two Binary Grids Represented as Quad-Trees](https://leetcode.com/problems/logical-or-of-two-binary-grids-represented-as-quad-trees/) | `O(p) for p visited node pairs` | `O(h) recursion` | [Notes](legacy-0501-0600.md) |
| [559. Maximum Depth of N-ary Tree](https://leetcode.com/problems/maximum-depth-of-n-ary-tree/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0501-0600.md) |
| [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | `O(n)` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [561. Array Partition](https://leetcode.com/problems/array-partition/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0501-0600.md) |
| [563. Binary Tree Tilt](https://leetcode.com/problems/binary-tree-tilt/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0501-0600.md) |
| [564. Find the Closest Palindrome](https://leetcode.com/problems/find-the-closest-palindrome/) | `O(L) bounded integer arithmetic` | `O(L)` | [Notes](backfill-444-596.md) |
| [565. Array Nesting](https://leetcode.com/problems/array-nesting/) | `O(n) across all walks` | `O(n)` | [Notes](legacy-0501-0600.md) |
| [566. Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) | `O(mn)` | `O(mn) for the flat list` | [Notes](legacy-0501-0600.md) |
| [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) | `O(m + n)` | `O(1) fixed alphabet` | [Notes](legacy-0501-0600.md) |
| [572. Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | `O(mn)` | `O(h) recursion in the host tree` | [Notes](legacy-0501-0600.md) |
| [575. Distribute Candies](https://leetcode.com/problems/distribute-candies/) | `O(n)` | `O(u)` | [Notes](legacy-0501-0600.md) |
| [576. Out of Boundary Paths](https://leetcode.com/problems/out-of-boundary-paths/) | `O(mn(k + 1)) for k moves` | `O(mn)` | [Notes](legacy-0501-0600.md) |
| [581. Shortest Unsorted Continuous Subarray](https://leetcode.com/problems/shortest-unsorted-continuous-subarray/) | `O(n)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [583. Delete Operation for Two Strings](https://leetcode.com/problems/delete-operation-for-two-strings/) | `O(mn)` | `O(mn)` | [Notes](legacy-0501-0600.md) |
| [587. Erect the Fence](https://leetcode.com/problems/erect-the-fence/) | `O(n log n)` | `O(n)` | [Notes](backfill-444-596.md) |
| [589. N-ary Tree Preorder Traversal](https://leetcode.com/problems/n-ary-tree-preorder-traversal/) | `O(nh) with repeated copying` | `O(n) for lists and recursion` | [Notes](legacy-0501-0600.md) |
| [590. N-ary Tree Postorder Traversal](https://leetcode.com/problems/n-ary-tree-postorder-traversal/) | `O(n)` | `O(n) including the reversed copy` | [Notes](legacy-0501-0600.md) |
| [591. Tag Validator](https://leetcode.com/problems/tag-validator/) | `O(n)` | `O(n)` | [Notes](backfill-444-596.md) |
| [592. Fraction Addition and Subtraction](https://leetcode.com/problems/fraction-addition-and-subtraction/) | `O(n) bounded denominators` | `O(n)` | [Notes](backfill-444-596.md) |
| [593. Valid Square](https://leetcode.com/problems/valid-square/) | `O(1)` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [594. Longest Harmonious Subsequence](https://leetcode.com/problems/longest-harmonious-subsequence/) | `O(n)` | `O(u)` | [Notes](legacy-0501-0600.md) |
| [598. Range Addition II](https://leetcode.com/problems/range-addition-ii/) | `O(k) for k operations` | `O(1)` | [Notes](legacy-0501-0600.md) |
| [599. Minimum Index Sum of Two Lists](https://leetcode.com/problems/minimum-index-sum-of-two-lists/) | `O(T) for T total characters` | `O(m)` | [Notes](legacy-0501-0600.md) |
| [600. Non-negative Integers without Consecutive Ones](https://leetcode.com/problems/non-negative-integers-without-consecutive-ones/) | `O(log n)` | `O(log n)` | [Notes](backfill-600-685.md) |

## 0601-0700

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [605. Can Place Flowers](https://leetcode.com/problems/can-place-flowers/) | `O(n) for n plots` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [606. Construct String from Binary Tree](https://leetcode.com/problems/construct-string-from-binary-tree/) | `O(nh) for bounded labels` | `O(n) for strings and recursion` | [Notes](legacy-0601-0700.md) |
| [609. Find Duplicate File in System](https://leetcode.com/problems/find-duplicate-file-in-system/) | `O(T + P) for input text T and expanded path length P` | `O(T + P)` | [Notes](legacy-0601-0700.md) |
| [611. Valid Triangle Number](https://leetcode.com/problems/valid-triangle-number/) | `O(n²) amortized over pointer moves` | `O(n) for sorting` | [Notes](legacy-0601-0700.md) |
| [617. Merge Two Binary Trees](https://leetcode.com/problems/merge-two-binary-trees/) | `O(p + 1) for p overlapping nodes` | `O(h) recursion` | [Notes](legacy-0601-0700.md) |
| [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | `O(n) for n tasks` | `O(1) fixed alphabet` | [Notes](legacy-0601-0700.md) |
| [622. Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | `O(k) build, O(1) per operation` | `O(k)` | [Notes](legacy-0601-0700.md) |
| [623. Add One Row to Tree](https://leetcode.com/problems/add-one-row-to-tree/) | `O(n)` | `O(w)` | [Notes](legacy-0601-0700.md) |
| [624. Maximum Distance in Arrays](https://leetcode.com/problems/maximum-distance-in-arrays/) | `O(m)` | `O(m) due to slice` | [Notes](backfill-600-685.md) |
| [628. Maximum Product of Three Numbers](https://leetcode.com/problems/maximum-product-of-three-numbers/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0601-0700.md) |
| [629. K Inverse Pairs Array](https://leetcode.com/problems/k-inverse-pairs-array/) | `O(nk)` | `O(k)` | [Notes](backfill-600-685.md) |
| [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) | `O(n log n)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [632. Smallest Range Covering Elements from K Lists](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/) | `O(n log(k + 1)) for n total values` | `O(k)` | [Notes](legacy-0601-0700.md) |
| [633. Sum of Square Numbers](https://leetcode.com/problems/sum-of-square-numbers/) | `O(√c)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [636. Exclusive Time of Functions](https://leetcode.com/problems/exclusive-time-of-functions/) | `O(n + k) for n functions and k bounded log entries` | `O(h) for call depth h` | [Notes](legacy-0601-0700.md) |
| [637. Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | `O(n)` | `O(w)` | [Notes](legacy-0601-0700.md) |
| [638. Shopping Offers](https://leetcode.com/problems/shopping-offers/) | `O(Sn(k + 1))` | `O(Sn) including recursion` | [Notes](legacy-0601-0700.md) |
| [639. Decode Ways II](https://leetcode.com/problems/decode-ways-ii/) | `O(n)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [640. Solve the Equation](https://leetcode.com/problems/solve-the-equation/) | `O(n)` | `O(n)` | [Notes](backfill-600-685.md) |
| [641. Design Circular Deque](https://leetcode.com/problems/design-circular-deque/) | `O(k) build, O(1) per operation` | `O(k)` | [Notes](legacy-0601-0700.md) |
| [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | `O(n)` | `O(k) for the first slice` | [Notes](legacy-0601-0700.md) |
| [645. Set Mismatch](https://leetcode.com/problems/set-mismatch/) | `O(n)` | `O(n)` | [Notes](backfill-600-685.md) |
| [646. Maximum Length of Pair Chain](https://leetcode.com/problems/maximum-length-of-pair-chain/) | `O(n log n)` | `O(n) for sorting` | [Notes](legacy-0601-0700.md) |
| [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | `O(n²)` | `O(n²)` | [Notes](legacy-0601-0700.md) |
| [648. Replace Words](https://leetcode.com/problems/replace-words/) | `O(r log r + nrL + T)` | `O(r + T) for sorting and split words` | [Notes](legacy-0601-0700.md) |
| [649. Dota2 Senate](https://leetcode.com/problems/dota2-senate/) | `O(n)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [650. 2 Keys Keyboard](https://leetcode.com/problems/2-keys-keyboard/) | `O(n) for a prime input` | `O(log n) stored factors` | [Notes](legacy-0601-0700.md) |
| [652. Find Duplicate Subtrees](https://leetcode.com/problems/find-duplicate-subtrees/) | `O(nh) for bounded labels` | `O(nh) stored strings and recursion` | [Notes](legacy-0601-0700.md) |
| [653. Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | `O(n)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [654. Maximum Binary Tree](https://leetcode.com/problems/maximum-binary-tree/) | `O(n) total, O(1) amortized per element` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [655. Print Binary Tree](https://leetcode.com/problems/print-binary-tree/) | `O(h·2ʰ)` | `O(h + w) recursion and queue` | [Notes](legacy-0601-0700.md) |
| [657. Robot Return to Origin](https://leetcode.com/problems/robot-return-to-origin/) | `O(n)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [658. Find K Closest Elements](https://leetcode.com/problems/find-k-closest-elements/) | `O(log(n − k + 1) + k)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [659. Split Array into Consecutive Subsequences](https://leetcode.com/problems/split-array-into-consecutive-subsequences/) | `O(n)` | `O(u)` | [Notes](legacy-0601-0700.md) |
| [661. Image Smoother](https://leetcode.com/problems/image-smoother/) | `O(mn)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [662. Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | `O(n) index operations, up to O(nh) bit work` | `O(w) indices of up to h bits each` | [Notes](legacy-0601-0700.md) |
| [664. Strange Printer](https://leetcode.com/problems/strange-printer/) | `O(n³)` | `O(n²)` | [Notes](legacy-0601-0700.md) |
| [665. Non-decreasing Array](https://leetcode.com/problems/non-decreasing-array/) | `O(n)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [667. Beautiful Arrangement II](https://leetcode.com/problems/beautiful-arrangement-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [668. Kth Smallest Number in Multiplication Table](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/) | `O(m log(mn))` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [669. Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0601-0700.md) |
| [670. Maximum Swap](https://leetcode.com/problems/maximum-swap/) | `O(d) for d digits` | `O(d)` | [Notes](legacy-0601-0700.md) |
| [671. Second Minimum Node In a Binary Tree](https://leetcode.com/problems/second-minimum-node-in-a-binary-tree/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0601-0700.md) |
| [672. Bulb Switcher II](https://leetcode.com/problems/bulb-switcher-ii/) | `O(1)` | `O(1)` | [Notes](backfill-600-685.md) |
| [673. Number of Longest Increasing Subsequence](https://leetcode.com/problems/number-of-longest-increasing-subsequence/) | `O(n²)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [674. Longest Continuous Increasing Subsequence](https://leetcode.com/problems/longest-continuous-increasing-subsequence/) | `O(n)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [675. Cut Off Trees for Golf Event](https://leetcode.com/problems/cut-off-trees-for-golf-event/) | `O(mn(t + 1) + t log(t + 1))` | `O(mn)` | [Notes](legacy-0601-0700.md) |
| [676. Implement Magic Dictionary](https://leetcode.com/problems/implement-magic-dictionary/) | `O(T) build for T characters, O(L²) per query` | `O(n) references and O(L) query space` | [Notes](legacy-0601-0700.md) |
| [677. Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/) | `O(L) insert, O(p) for a prefix of length p` | `O(T) for T stored key characters` | [Notes](legacy-0601-0700.md) |
| [678. Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) | `O(n)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [679. 24 Game](https://leetcode.com/problems/24-game/) | `O(1) for four cards` | `O(1)` | [Notes](backfill-600-685.md) |
| [680. Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/) | `O(n)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [682. Baseball Game](https://leetcode.com/problems/baseball-game/) | `O(n)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | `O(n log n) amortized total` | `O(n) including recursion` | [Notes](legacy-0601-0700.md) |
| [685. Redundant Connection II](https://leetcode.com/problems/redundant-connection-ii/) | `O(n alpha(n))` | `O(n)` | [Notes](backfill-600-685.md) |
| [686. Repeated String Match](https://leetcode.com/problems/repeated-string-match/) | `O((m + n)(1 + n/m)) assuming linear substring search` | `O(m + n) for repetitions` | [Notes](legacy-0601-0700.md) |
| [687. Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0601-0700.md) |
| [688. Knight Probability in Chessboard](https://leetcode.com/problems/knight-probability-in-chessboard/) | `O((k + 1)n²)` | `O((k + 1)n²)` | [Notes](legacy-0601-0700.md) |
| [689. Maximum Sum of 3 Non-Overlapping Subarrays](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/) | `O(n)` | `O(n)` | [Notes](backfill-689-721.md) |
| [690. Employee Importance](https://leetcode.com/problems/employee-importance/) | `O(n)` | `O(n) including recursion` | [Notes](legacy-0601-0700.md) |
| [691. Stickers to Spell Word](https://leetcode.com/problems/stickers-to-spell-word/) | `Exponential in target length` | `State cache` | [Notes](backfill-689-721.md) |
| [692. Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | `O(T + uL log u)` | `O(u)` | [Notes](legacy-0601-0700.md) |
| [693. Binary Number with Alternating Bits](https://leetcode.com/problems/binary-number-with-alternating-bits/) | `O(log n) word operations` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | `O(mn)` | `O(mn)` | [Notes](legacy-0601-0700.md) |
| [696. Count Binary Substrings](https://leetcode.com/problems/count-binary-substrings/) | `O(n)` | `O(1)` | [Notes](legacy-0601-0700.md) |
| [697. Degree of an Array](https://leetcode.com/problems/degree-of-an-array/) | `O(n)` | `O(n)` | [Notes](backfill-689-721.md) |
| [698. Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | `O(n 2^n)` | `O(2^n)` | [Notes](backfill-689-721.md) |
| [699. Falling Squares](https://leetcode.com/problems/falling-squares/) | `O(n²)` | `O(n)` | [Notes](legacy-0601-0700.md) |
| [700. Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | `O(h)` | `O(h) recursion` | [Notes](legacy-0601-0700.md) |

## 0701-0800

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [701. Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | `O(h)` | `O(h) recursion` | [Notes](legacy-0701-0800.md) |
| [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | `O(n log(k + 1)) build, O(log(k + 1)) per addition` | `O(k)` | [Notes](legacy-0701-0800.md) |
| [704. Binary Search](https://leetcode.com/problems/binary-search/) | `O(log n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [705. Design HashSet](https://leetcode.com/problems/design-hashset/) | `O(n) per operation` | `O(n) stored` | [Notes](legacy-0701-0800.md) |
| [706. Design HashMap](https://leetcode.com/problems/design-hashmap/) | `O(1) expected per operation` | `O(n+B)` | [Notes](backfill-689-721.md) |
| [707. Design Linked List](https://leetcode.com/problems/design-linked-list/) | `O(1) at the head, O(n) for tail or arbitrary index` | `O(n) stored, O(1) per operation` | [Notes](legacy-0701-0800.md) |
| [709. To Lower Case](https://leetcode.com/problems/to-lower-case/) | `O(n)` | `O(1) beyond the result` | [Notes](legacy-0701-0800.md) |
| [710. Random Pick with Blacklist](https://leetcode.com/problems/random-pick-with-blacklist/) | `O(b) setup, O(1) pick` | `O(b)` | [Notes](backfill-689-721.md) |
| [712. Minimum ASCII Delete Sum for Two Strings](https://leetcode.com/problems/minimum-ascii-delete-sum-for-two-strings/) | `O(mn)` | `O(mn)` | [Notes](legacy-0701-0800.md) |
| [713. Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | `O(n) amortized` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [714. Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [715. Range Module](https://leetcode.com/problems/range-module/) | `O(n) update, O(log n) query` | `O(n)` | [Notes](backfill-689-721.md) |
| [717. 1-bit and 2-bit Characters](https://leetcode.com/problems/1-bit-and-2-bit-characters/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [718. Maximum Length of Repeated Subarray](https://leetcode.com/problems/maximum-length-of-repeated-subarray/) | `O(mn)` | `O(mn)` | [Notes](legacy-0701-0800.md) |
| [719. Find K-th Smallest Pair Distance](https://leetcode.com/problems/find-k-th-smallest-pair-distance/) | `O(n log n + n log(D + 1))` | `O(n) for sorting` | [Notes](legacy-0701-0800.md) |
| [720. Longest Word in Dictionary](https://leetcode.com/problems/longest-word-in-dictionary/) | `O(T) for T total characters` | `O(T)` | [Notes](legacy-0701-0800.md) |
| [721. Accounts Merge](https://leetcode.com/problems/accounts-merge/) | `O(E log E)` | `O(E)` | [Notes](backfill-689-721.md) |
| [722. Remove Comments](https://leetcode.com/problems/remove-comments/) | `O(T)` | `O(T) for the longest joined line` | [Notes](legacy-0701-0800.md) |
| [724. Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [725. Split Linked List in Parts](https://leetcode.com/problems/split-linked-list-in-parts/) | `O(n + k)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [726. Number of Atoms](https://leetcode.com/problems/number-of-atoms/) | `O(n²) upper bound including string copies` | `O(n) for maps, slices and recursion` | [Notes](legacy-0701-0800.md) |
| [728. Self Dividing Numbers](https://leetcode.com/problems/self-dividing-numbers/) | `O(rd)` | `O(d) digit string` | [Notes](legacy-0701-0800.md) |
| [729. My Calendar I](https://leetcode.com/problems/my-calendar-i/) | `O(n) per booking` | `O(n) stored` | [Notes](legacy-0701-0800.md) |
| [730. Count Different Palindromic Subsequences](https://leetcode.com/problems/count-different-palindromic-subsequences/) | `O(n²) amortized across all intervals` | `O(n²)` | [Notes](legacy-0701-0800.md) |
| [731. My Calendar II](https://leetcode.com/problems/my-calendar-ii/) | `O(n) per booking` | `O(n) events and disjoint overlaps` | [Notes](legacy-0701-0800.md) |
| [732. My Calendar III](https://leetcode.com/problems/my-calendar-iii/) | `O(u log u) per booking` | `O(u)` | [Notes](legacy-0701-0800.md) |
| [733. Flood Fill](https://leetcode.com/problems/flood-fill/) | `O(mn)` | `O(mn)` | [Notes](legacy-0701-0800.md) |
| [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | `O(n) amortized` | `O(n) peak stack` | [Notes](legacy-0701-0800.md) |
| [736. Parse Lisp Expression](https://leetcode.com/problems/parse-lisp-expression/) | `O(n)` | `O(n)` | [Notes](backfill-736-786.md) |
| [738. Monotone Increasing Digits](https://leetcode.com/problems/monotone-increasing-digits/) | `O(d) for d digits` | `O(d)` | [Notes](legacy-0701-0800.md) |
| [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | `O(n) amortized` | `O(n)` | [Notes](legacy-0701-0800.md) |
| [740. Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | `O(n + M) for maximum value M` | `O(M)` | [Notes](legacy-0701-0800.md) |
| [741. Cherry Pickup](https://leetcode.com/problems/cherry-pickup/) | `O(n^3)` | `O(n^2)` | [Notes](backfill-736-786.md) |
| [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | `O(V + E log(E + 1))` | `O(V + E)` | [Notes](legacy-0701-0800.md) |
| [744. Find Smallest Letter Greater Than Target](https://leetcode.com/problems/find-smallest-letter-greater-than-target/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [745. Prefix and Suffix Search](https://leetcode.com/problems/prefix-and-suffix-search/) | `O(T) build for T characters, O(L + n) query over n words` | `O(T) stored, O(L) for the reversed suffix` | [Notes](legacy-0701-0800.md) |
| [746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | `O(n)` | `O(n)` | [Notes](legacy-0701-0800.md) |
| [747. Largest Number At Least Twice of Others](https://leetcode.com/problems/largest-number-at-least-twice-of-others/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [748. Shortest Completing Word](https://leetcode.com/problems/shortest-completing-word/) | `O(p + T)` | `O(p) for filtered text with a fixed alphabet` | [Notes](legacy-0701-0800.md) |
| [749. Contain Virus](https://leetcode.com/problems/contain-virus/) | `O((mn)^2)` | `O(mn)` | [Notes](backfill-736-786.md) |
| [752. Open the Lock](https://leetcode.com/problems/open-the-lock/) | `O(D + S) for D dead ends and S visited codes` | `O(D + S) with S ≤ 10⁴` | [Notes](legacy-0701-0800.md) |
| [753. Cracking the Safe](https://leetcode.com/problems/cracking-the-safe/) | `O(k^n)` | `O(k^n)` | [Notes](backfill-736-786.md) |
| [754. Reach a Number](https://leetcode.com/problems/reach-a-number/) | `O(1) bounded adjustments` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [756. Pyramid Transition Matrix](https://leetcode.com/problems/pyramid-transition-matrix/) | `Exponential in row length` | `State cache` | [Notes](backfill-736-786.md) |
| [757. Set Intersection Size At Least Two](https://leetcode.com/problems/set-intersection-size-at-least-two/) | `O(n log n)` | `O(n) sort` | [Notes](backfill-736-786.md) |
| [761. Special Binary String](https://leetcode.com/problems/special-binary-string/) | `O(n² log n) upper bound including string comparisons` | `O(n²) retained slices and recursion` | [Notes](legacy-0701-0800.md) |
| [762. Prime Number of Set Bits in Binary Representation](https://leetcode.com/problems/prime-number-of-set-bits-in-binary-representation/) | `O(rb) for r integers of up to b bits` | `O(1) words` | [Notes](legacy-0701-0800.md) |
| [763. Partition Labels](https://leetcode.com/problems/partition-labels/) | `O(n)` | `O(1) fixed alphabet` | [Notes](legacy-0701-0800.md) |
| [764. Largest Plus Sign](https://leetcode.com/problems/largest-plus-sign/) | `O(n^2)` | `O(n^2)` | [Notes](backfill-736-786.md) |
| [765. Couples Holding Hands](https://leetcode.com/problems/couples-holding-hands/) | `O(n)` | `O(n)` | [Notes](legacy-0701-0800.md) |
| [766. Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) | `O(mn)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [767. Reorganize String](https://leetcode.com/problems/reorganize-string/) | `O(n) fixed alphabet` | `O(n) character buffer` | [Notes](legacy-0701-0800.md) |
| [768. Max Chunks To Make Sorted II](https://leetcode.com/problems/max-chunks-to-make-sorted-ii/) | `O(n)` | `O(n)` | [Notes](backfill-736-786.md) |
| [769. Max Chunks To Make Sorted](https://leetcode.com/problems/max-chunks-to-make-sorted/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [770. Basic Calculator IV](https://leetcode.com/problems/basic-calculator-iv/) | `Output-dependent` | `Output-dependent` | [Notes](backfill-736-786.md) |
| [771. Jewels and Stones](https://leetcode.com/problems/jewels-and-stones/) | `O(m + n)` | `O(u)` | [Notes](legacy-0701-0800.md) |
| [773. Sliding Puzzle](https://leetcode.com/problems/sliding-puzzle/) | `O(S) for S visited states, S ≤ 6!` | `O(S)` | [Notes](legacy-0701-0800.md) |
| [775. Global and Local Inversions](https://leetcode.com/problems/global-and-local-inversions/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [777. Swap Adjacent in LR String](https://leetcode.com/problems/swap-adjacent-in-lr-string/) | `O(n)` | `O(n)` | [Notes](backfill-736-786.md) |
| [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | `O(n² log n)` | `O(n²)` | [Notes](legacy-0701-0800.md) |
| [779. K-th Symbol in Grammar](https://leetcode.com/problems/k-th-symbol-in-grammar/) | `O(n) bounded integer operations` | `O(n) recursion` | [Notes](legacy-0701-0800.md) |
| [780. Reaching Points](https://leetcode.com/problems/reaching-points/) | `O(log M) for maximum target coordinate M` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [781. Rabbits in Forest](https://leetcode.com/problems/rabbits-in-forest/) | `O(n)` | `O(u)` | [Notes](legacy-0701-0800.md) |
| [782. Transform to Chessboard](https://leetcode.com/problems/transform-to-chessboard/) | `O(n^2)` | `O(n)` | [Notes](backfill-736-786.md) |
| [783. Minimum Distance Between BST Nodes](https://leetcode.com/problems/minimum-distance-between-bst-nodes/) | `O(n)` | `O(h) recursion` | [Notes](legacy-0701-0800.md) |
| [784. Letter Case Permutation](https://leetcode.com/problems/letter-case-permutation/) | `O(n²·2ᵃ) upper bound` | `O(n²) active path copies and recursion` | [Notes](legacy-0701-0800.md) |
| [785. Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) | `O(V + E)` | `O(V) including recursion` | [Notes](legacy-0701-0800.md) |
| [786. K-th Smallest Prime Fraction](https://leetcode.com/problems/k-th-smallest-prime-fraction/) | `O((n+k) log n)` | `O(n)` | [Notes](backfill-736-786.md) |
| [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | `O((k + 1)(V + E))` | `O(V) including the copy` | [Notes](legacy-0701-0800.md) |
| [788. Rotated Digits](https://leetcode.com/problems/rotated-digits/) | `O(nd²) upper bound with repeated concatenation of up to d digits` | `O(d)` | [Notes](legacy-0701-0800.md) |
| [789. Escape The Ghosts](https://leetcode.com/problems/escape-the-ghosts/) | `O(n) for n ghosts` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [790. Domino and Tromino Tiling](https://leetcode.com/problems/domino-and-tromino-tiling/) | `O(n)` | `O(n)` | [Notes](legacy-0701-0800.md) |
| [791. Custom Sort String](https://leetcode.com/problems/custom-sort-string/) | `O(n) fixed alphabet` | `O(n) temporary strings` | [Notes](legacy-0701-0800.md) |
| [792. Number of Matching Subsequences](https://leetcode.com/problems/number-of-matching-subsequences/) | `O(S + M log S)` | `O(S + W)` | [Notes](continuation-2026-12.md) |
| [793. Preimage Size of Factorial Zeroes Function](https://leetcode.com/problems/preimage-size-of-factorial-zeroes-function/) | `O(log²(k + 2))` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [794. Valid Tic-Tac-Toe State](https://leetcode.com/problems/valid-tic-tac-toe-state/) | `O(1) fixed board` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [795. Number of Subarrays with Bounded Maximum](https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum/) | `O(n)` | `O(1)` | [Notes](legacy-0701-0800.md) |
| [796. Rotate String](https://leetcode.com/problems/rotate-string/) | `O(n) assuming linear substring search` | `O(n)` | [Notes](legacy-0701-0800.md) |
| [797. All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | `O(n·2ⁿ) worst case for n vertices` | `O(n²) active path copies and recursion` | [Notes](legacy-0701-0800.md) |
| [798. Smallest Rotation with Highest Score](https://leetcode.com/problems/smallest-rotation-with-highest-score/) | `O(n)` | `O(n)` | [Notes](legacy-0701-0800.md) |
| [799. Champagne Tower](https://leetcode.com/problems/champagne-tower/) | `O(100²) setup and O((r + 1)²) updates` | `O(100²) fixed table` | [Notes](legacy-0701-0800.md) |

## 0801-0900

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [801. Minimum Swaps To Make Sequences Increasing](https://leetcode.com/problems/minimum-swaps-to-make-sequences-increasing/) | `O(n)` | `O(1)` | [Notes](continuation-2026-12.md) |
| [802. Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | `O(V + E)` | `O(V + E)` | [Notes](continuation-2026-12.md) |
| [803. Bricks Falling When Hit](https://leetcode.com/problems/bricks-falling-when-hit/) | `O((mn + h) α(mn))` | `O(mn + h)` | [Notes](continuation-2026-12.md) |
| [804. Unique Morse Code Words](https://leetcode.com/problems/unique-morse-code-words/) | `O(M)` | `O(M)` | [Notes](continuation-2026-12.md) |
| [805. Split Array With Same Average](https://leetcode.com/problems/split-array-with-same-average/) | `O(n²S/b) word operations` | `O(nS/b) words` | [Notes](continuation-2026-12.md) |
| [806. Number of Lines To Write String](https://leetcode.com/problems/number-of-lines-to-write-string/) | `O(n)` | `O(1)` | [Notes](continuation-2026-12.md) |
| [807. Max Increase to Keep City Skyline](https://leetcode.com/problems/max-increase-to-keep-city-skyline/) | `O(n²)` | `O(n)` | [Notes](continuation-2026-12.md) |
| [808. Soup Servings](https://leetcode.com/problems/soup-servings/) | `O(u²)` | `O(u²)` | [Notes](continuation-2026-12.md) |
| [809. Expressive Words](https://leetcode.com/problems/expressive-words/) | `O(S + M)` | `O(S + L)` | [Notes](continuation-2026-12.md) |
| [810. Chalkboard XOR Game](https://leetcode.com/problems/chalkboard-xor-game/) | `O(n)` | `O(1)` | [Notes](continuation-2026-12.md) |
| [811. Subdomain Visit Count](https://leetcode.com/problems/subdomain-visit-count/) | `O(M)` | `O(M)` | [Notes](continuation-2026-12.md) |
| [812. Largest Triangle Area](https://leetcode.com/problems/largest-triangle-area/) | `O(n³)` | `O(n)` | [Notes](continuation-2026-12.md) |
| [813. Largest Sum of Averages](https://leetcode.com/problems/largest-sum-of-averages/) | `O(kn²)` | `O(n)` | [Notes](continuation-2026-12.md) |
| [814. Binary Tree Pruning](https://leetcode.com/problems/binary-tree-pruning/) | `O(n)` | `O(tree height)` | [Notes](continuation-2026-12.md) |
| [815. Bus Routes](https://leetcode.com/problems/bus-routes/) | `O(R)` | `O(R)` | [Notes](continuation-2026-12.md) |
| [816. Ambiguous Coordinates](https://leetcode.com/problems/ambiguous-coordinates/) | `O(d⁴), including output strings` | `O(d⁴), including output strings` | [Notes](continuation-2026-12.md) |
| [817. Linked List Components](https://leetcode.com/problems/linked-list-components/) | `O(n + W)` | `O(W)` | [Notes](continuation-2026-12.md) |
| [818. Race Car](https://leetcode.com/problems/race-car/) | `O(t log t)` | `O(t)` | [Notes](continuation-2026-12.md) |
| [819. Most Common Word](https://leetcode.com/problems/most-common-word/) | `O(M)` | `O(M)` | [Notes](continuation-2026-12.md) |
| [820. Short Encoding of Words](https://leetcode.com/problems/short-encoding-of-words/) | `O(WL²)` | `O(WL)` | [Notes](continuation-2026-12.md) |
| [821. Shortest Distance to a Character](https://leetcode.com/problems/shortest-distance-to-a-character/) | `O(n)` | `O(1), excluding output` | [Notes](continuation-821-840.md) |
| [822. Card Flipping Game](https://leetcode.com/problems/card-flipping-game/) | `O(n)` | `O(n)` | [Notes](continuation-821-840.md) |
| [823. Binary Trees With Factors](https://leetcode.com/problems/binary-trees-with-factors/) | `O(n²)` | `O(n)` | [Notes](continuation-821-840.md) |
| [824. Goat Latin](https://leetcode.com/problems/goat-latin/) | `O(n + w²)` | `O(n + w²)` | [Notes](continuation-821-840.md) |
| [825. Friends Of Appropriate Ages](https://leetcode.com/problems/friends-of-appropriate-ages/) | `O(n + 120)` | `O(120)` | [Notes](continuation-821-840.md) |
| [826. Most Profit Assigning Work](https://leetcode.com/problems/most-profit-assigning-work/) | `O(n log n + m log m)` | `O(n + m)` | [Notes](continuation-821-840.md) |
| [827. Making A Large Island](https://leetcode.com/problems/making-a-large-island/) | `O(n²)` | `O(n²)` | [Notes](continuation-821-840.md) |
| [828. Count Unique Characters of All Substrings of a Given String](https://leetcode.com/problems/count-unique-characters-of-all-substrings-of-a-given-string/) | `O(n)` | `O(26)` | [Notes](continuation-821-840.md) |
| [829. Consecutive Numbers Sum](https://leetcode.com/problems/consecutive-numbers-sum/) | `O(√n)` | `O(1)` | [Notes](continuation-821-840.md) |
| [830. Positions of Large Groups](https://leetcode.com/problems/positions-of-large-groups/) | `O(n)` | `O(1), excluding output` | [Notes](continuation-821-840.md) |
| [831. Masking Personal Information](https://leetcode.com/problems/masking-personal-information/) | `O(n)` | `O(n)` | [Notes](continuation-821-840.md) |
| [832. Flipping an Image](https://leetcode.com/problems/flipping-an-image/) | `O(n²)` | `O(n²), including output` | [Notes](continuation-821-840.md) |
| [833. Find And Replace in String](https://leetcode.com/problems/find-and-replace-in-string/) | `O(n + k log k + q)` | `O(n + k + q)` | [Notes](continuation-821-840.md) |
| [834. Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) | `O(n)` | `O(n)` | [Notes](continuation-821-840.md) |
| [835. Image Overlap](https://leetcode.com/problems/image-overlap/) | `O(n² + ab)` | `O(n²)` | [Notes](continuation-821-840.md) |
| [836. Rectangle Overlap](https://leetcode.com/problems/rectangle-overlap/) | `O(1)` | `O(1)` | [Notes](continuation-821-840.md) |
| [837. New 21 Game](https://leetcode.com/problems/new-21-game/) | `O(n)` | `O(n)` | [Notes](continuation-821-840.md) |
| [838. Push Dominoes](https://leetcode.com/problems/push-dominoes/) | `O(n)` | `O(n)` | [Notes](continuation-821-840.md) |
| [839. Similar String Groups](https://leetcode.com/problems/similar-string-groups/) | `O(n²L)` | `O(n)` | [Notes](continuation-821-840.md) |
| [840. Magic Squares In Grid](https://leetcode.com/problems/magic-squares-in-grid/) | `O(rc)` | `O(1)` | [Notes](continuation-821-840.md) |
| [841. Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | `O(V+E)` | `O(V)` | [Notes](continuation-841-860.md) |
| [842. Split Array into Fibonacci Sequence](https://leetcode.com/problems/split-array-into-fibonacci-sequence/) | `O(B²n)` | `O(n)` | [Notes](continuation-841-860.md) |
| [843. Guess the Word](https://leetcode.com/problems/guess-the-word/) | `O(n²L + gn²)` | `O(n²)` | [Notes](continuation-841-860.md) |
| [844. Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) | `O(n+m)` | `O(1)` | [Notes](continuation-841-860.md) |
| [845. Longest Mountain in Array](https://leetcode.com/problems/longest-mountain-in-array/) | `O(n)` | `O(1)` | [Notes](continuation-841-860.md) |
| [846. Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | `O(n log n)` | `O(n)` | [Notes](continuation-841-860.md) |
| [847. Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | `O(E·2ⁿ + n·2ⁿ)` | `O(n·2ⁿ)` | [Notes](continuation-841-860.md) |
| [848. Shifting Letters](https://leetcode.com/problems/shifting-letters/) | `O(n)` | `O(n), including output` | [Notes](continuation-841-860.md) |
| [849. Maximize Distance to Closest Person](https://leetcode.com/problems/maximize-distance-to-closest-person/) | `O(n)` | `O(1)` | [Notes](continuation-841-860.md) |
| [850. Rectangle Area II](https://leetcode.com/problems/rectangle-area-ii/) | `O(n² log n)` | `O(n)` | [Notes](continuation-841-860.md) |
| [851. Loud and Rich](https://leetcode.com/problems/loud-and-rich/) | `O(V+E)` | `O(V+E)` | [Notes](continuation-841-860.md) |
| [852. Peak Index in a Mountain Array](https://leetcode.com/problems/peak-index-in-a-mountain-array/) | `O(log n)` | `O(1)` | [Notes](continuation-841-860.md) |
| [853. Car Fleet](https://leetcode.com/problems/car-fleet/) | `O(n log n)` | `O(n)` | [Notes](continuation-841-860.md) |
| [854. K-Similar Strings](https://leetcode.com/problems/k-similar-strings/) | `O(Sn²)` | `O(Sn)` | [Notes](continuation-841-860.md) |
| [855. Exam Room](https://leetcode.com/problems/exam-room/) | `O(log q) amortized per operation` | `O(q)` | [Notes](continuation-841-860.md) |
| [856. Score of Parentheses](https://leetcode.com/problems/score-of-parentheses/) | `O(n)` | `O(1)` | [Notes](continuation-841-860.md) |
| [857. Minimum Cost to Hire K Workers](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/) | `O(n log n)` | `O(n)` | [Notes](continuation-841-860.md) |
| [858. Mirror Reflection](https://leetcode.com/problems/mirror-reflection/) | `O(log p)` | `O(1)` | [Notes](continuation-841-860.md) |
| [859. Buddy Strings](https://leetcode.com/problems/buddy-strings/) | `O(n)` | `O(1) for fixed alphabet` | [Notes](continuation-841-860.md) |
| [860. Lemonade Change](https://leetcode.com/problems/lemonade-change/) | `O(n)` | `O(1)` | [Notes](continuation-841-860.md) |
| [861. Score After Flipping Matrix](https://leetcode.com/problems/score-after-flipping-matrix/) | `O(mn)` | `O(1)` | [Notes](continuation-861-880.md) |
| [862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | `O(n)` | `O(n)` | [Notes](continuation-861-880.md) |
| [863. All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | `O(n)` | `O(n)` | [Notes](continuation-861-880.md) |
| [864. Shortest Path to Get All Keys](https://leetcode.com/problems/shortest-path-to-get-all-keys/) | `O(mn·2ᵏ)` | `O(mn·2ᵏ)` | [Notes](continuation-861-880.md) |
| [865. Smallest Subtree with all the Deepest Nodes](https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/) | `O(n)` | `O(h)` | [Notes](continuation-861-880.md) |
| [866. Prime Palindrome](https://leetcode.com/problems/prime-palindrome/) | `O(P√A)` | `O(log A)` | [Notes](continuation-861-880.md) |
| [867. Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | `O(mn)` | `O(mn) including output` | [Notes](continuation-861-880.md) |
| [868. Binary Gap](https://leetcode.com/problems/binary-gap/) | `O(log n)` | `O(1)` | [Notes](continuation-861-880.md) |
| [869. Reordered Power of 2](https://leetcode.com/problems/reordered-power-of-2/) | `O(31·d log d)` | `O(d)` | [Notes](continuation-861-880.md) |
| [870. Advantage Shuffle](https://leetcode.com/problems/advantage-shuffle/) | `O(n log n)` | `O(n)` | [Notes](continuation-861-880.md) |
| [871. Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | `O(n log n)` | `O(n)` | [Notes](continuation-861-880.md) |
| [872. Leaf-Similar Trees](https://leetcode.com/problems/leaf-similar-trees/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-861-880.md) |
| [873. Length of Longest Fibonacci Subsequence](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/) | `O(n²)` | `O(n²)` | [Notes](continuation-861-880.md) |
| [874. Walking Robot Simulation](https://leetcode.com/problems/walking-robot-simulation/) | `O(c+b)` | `O(b)` | [Notes](continuation-861-880.md) |
| [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | `O(n log M)` | `O(1)` | [Notes](continuation-861-880.md) |
| [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | `O(n)` | `O(1)` | [Notes](continuation-861-880.md) |
| [877. Stone Game](https://leetcode.com/problems/stone-game/) | `O(1)` | `O(1)` | [Notes](continuation-861-880.md) |
| [878. Nth Magical Number](https://leetcode.com/problems/nth-magical-number/) | `O(log(n·min(a,b)))` | `O(1)` | [Notes](continuation-861-880.md) |
| [879. Profitable Schemes](https://leetcode.com/problems/profitable-schemes/) | `O(g·n·p)` | `O(np)` | [Notes](continuation-861-880.md) |
| [880. Decoded String at Index](https://leetcode.com/problems/decoded-string-at-index/) | `O(n)` | `O(1)` | [Notes](continuation-861-880.md) |
| [881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | `O(n log n)` | `O(n)` | [Notes](continuation-881-900.md) |
| [882. Reachable Nodes In Subdivided Graph](https://leetcode.com/problems/reachable-nodes-in-subdivided-graph/) | `O((V+E) log(V+E))` | `O(V+E)` | [Notes](continuation-881-900.md) |
| [883. Projection Area of 3D Shapes](https://leetcode.com/problems/projection-area-of-3d-shapes/) | `O(n²)` | `O(n)` | [Notes](continuation-881-900.md) |
| [884. Uncommon Words from Two Sentences](https://leetcode.com/problems/uncommon-words-from-two-sentences/) | `O(L)` | `O(L)` | [Notes](continuation-881-900.md) |
| [885. Spiral Matrix III](https://leetcode.com/problems/spiral-matrix-iii/) | `O(max(m,n)²)` | `O(1), excluding output` | [Notes](continuation-881-900.md) |
| [886. Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) | `O(V+E)` | `O(V+E)` | [Notes](continuation-881-900.md) |
| [887. Super Egg Drop](https://leetcode.com/problems/super-egg-drop/) | `O(kM)` | `O(k)` | [Notes](continuation-881-900.md) |
| [888. Fair Candy Swap](https://leetcode.com/problems/fair-candy-swap/) | `O(n+m)` | `O(m)` | [Notes](continuation-881-900.md) |
| [889. Construct Binary Tree from Preorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/) | `O(n)` | `O(n)` | [Notes](continuation-881-900.md) |
| [890. Find and Replace Pattern](https://leetcode.com/problems/find-and-replace-pattern/) | `O(L)` | `O(w) excluding output` | [Notes](continuation-881-900.md) |
| [891. Sum of Subsequence Widths](https://leetcode.com/problems/sum-of-subsequence-widths/) | `O(n log n)` | `O(n)` | [Notes](continuation-881-900.md) |
| [892. Surface Area of 3D Shapes](https://leetcode.com/problems/surface-area-of-3d-shapes/) | `O(n²)` | `O(1)` | [Notes](continuation-881-900.md) |
| [893. Groups of Special-Equivalent Strings](https://leetcode.com/problems/groups-of-special-equivalent-strings/) | `O(nw log w)` | `O(nw)` | [Notes](continuation-881-900.md) |
| [894. All Possible Full Binary Trees](https://leetcode.com/problems/all-possible-full-binary-trees/) | `O(Tn)` | `O(Tn) including output` | [Notes](continuation-881-900.md) |
| [895. Maximum Frequency Stack](https://leetcode.com/problems/maximum-frequency-stack/) | `O(1) per operation` | `O(q)` | [Notes](continuation-881-900.md) |
| [896. Monotonic Array](https://leetcode.com/problems/monotonic-array/) | `O(n)` | `O(1)` | [Notes](continuation-881-900.md) |
| [897. Increasing Order Search Tree](https://leetcode.com/problems/increasing-order-search-tree/) | `O(n)` | `O(h)` | [Notes](continuation-881-900.md) |
| [898. Bitwise ORs of Subarrays](https://leetcode.com/problems/bitwise-ors-of-subarrays/) | `O(nb)` | `O(nb)` | [Notes](continuation-881-900.md) |
| [899. Orderly Queue](https://leetcode.com/problems/orderly-queue/) | `O(n²) if k=1; O(n log n) otherwise` | `O(n)` | [Notes](continuation-881-900.md) |
| [900. RLE Iterator](https://leetcode.com/problems/rle-iterator/) | `O(n+q) total` | `O(n)` | [Notes](continuation-881-900.md) |

## 0901-1000

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/) | `O(1) amortized per call` | `O(q)` | [Notes](continuation-901-920.md) |
| [902. Numbers At Most N Given Digit Set](https://leetcode.com/problems/numbers-at-most-n-given-digit-set/) | `O(d log b) arithmetic operations` | `O(d)` | [Notes](continuation-901-920.md) |
| [903. Valid Permutations for DI Sequence](https://leetcode.com/problems/valid-permutations-for-di-sequence/) | `O(n²)` | `O(n)` | [Notes](continuation-901-920.md) |
| [904. Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | `O(n)` | `O(1)` | [Notes](continuation-901-920.md) |
| [905. Sort Array By Parity](https://leetcode.com/problems/sort-array-by-parity/) | `O(n)` | `O(1)` | [Notes](continuation-901-920.md) |
| [906. Super Palindromes](https://leetcode.com/problems/super-palindromes/) | `O(R^(1/4) log R)` | `O(log R)` | [Notes](continuation-901-920.md) |
| [907. Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | `O(n)` | `O(n)` | [Notes](continuation-901-920.md) |
| [908. Smallest Range I](https://leetcode.com/problems/smallest-range-i/) | `O(n)` | `O(1)` | [Notes](continuation-901-920.md) |
| [909. Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/) | `O(n²)` | `O(n²)` | [Notes](continuation-901-920.md) |
| [910. Smallest Range II](https://leetcode.com/problems/smallest-range-ii/) | `O(n log n)` | `O(n)` | [Notes](continuation-901-920.md) |
| [911. Online Election](https://leetcode.com/problems/online-election/) | `O(n) construction, O(log n) query` | `O(n)` | [Notes](continuation-901-920.md) |
| [912. Sort an Array](https://leetcode.com/problems/sort-an-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-901-920.md) |
| [913. Cat and Mouse](https://leetcode.com/problems/cat-and-mouse/) | `O(n³)` | `O(n²)` | [Notes](continuation-901-920.md) |
| [914. X of a Kind in a Deck of Cards](https://leetcode.com/problems/x-of-a-kind-in-a-deck-of-cards/) | `O(n log n) bound` | `O(n)` | [Notes](continuation-901-920.md) |
| [915. Partition Array into Disjoint Intervals](https://leetcode.com/problems/partition-array-into-disjoint-intervals/) | `O(n)` | `O(1)` | [Notes](continuation-901-920.md) |
| [916. Word Subsets](https://leetcode.com/problems/word-subsets/) | `O(L)` | `O(1) excluding output` | [Notes](continuation-901-920.md) |
| [917. Reverse Only Letters](https://leetcode.com/problems/reverse-only-letters/) | `O(n)` | `O(n) including output` | [Notes](continuation-901-920.md) |
| [918. Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | `O(n)` | `O(1)` | [Notes](continuation-901-920.md) |
| [919. Complete Binary Tree Inserter](https://leetcode.com/problems/complete-binary-tree-inserter/) | `O(n) initialization, O(1) insertion` | `O(n+q)` | [Notes](continuation-901-920.md) |
| [920. Number of Music Playlists](https://leetcode.com/problems/number-of-music-playlists/) | `O(goal·n)` | `O(n)` | [Notes](continuation-901-920.md) |
| [921. Minimum Add to Make Parentheses Valid](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/) | `O(n)` | `O(1)` | [Notes](continuation-921-940.md) |
| [922. Sort Array By Parity II](https://leetcode.com/problems/sort-array-by-parity-ii/) | `O(n)` | `O(1)` | [Notes](continuation-921-940.md) |
| [923. 3Sum With Multiplicity](https://leetcode.com/problems/3sum-with-multiplicity/) | `O(n+v²)` | `O(v)` | [Notes](continuation-921-940.md) |
| [924. Minimize Malware Spread](https://leetcode.com/problems/minimize-malware-spread/) | `O(n²)` | `O(n)` | [Notes](continuation-921-940.md) |
| [925. Long Pressed Name](https://leetcode.com/problems/long-pressed-name/) | `O(n+m)` | `O(1)` | [Notes](continuation-921-940.md) |
| [926. Flip String to Monotone Increasing](https://leetcode.com/problems/flip-string-to-monotone-increasing/) | `O(n)` | `O(1)` | [Notes](continuation-921-940.md) |
| [927. Three Equal Parts](https://leetcode.com/problems/three-equal-parts/) | `O(n)` | `O(n)` | [Notes](continuation-921-940.md) |
| [928. Minimize Malware Spread II](https://leetcode.com/problems/minimize-malware-spread-ii/) | `O(n²)` | `O(n)` | [Notes](continuation-921-940.md) |
| [929. Unique Email Addresses](https://leetcode.com/problems/unique-email-addresses/) | `O(L)` | `O(L)` | [Notes](continuation-921-940.md) |
| [930. Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum/) | `O(n)` | `O(n)` | [Notes](continuation-921-940.md) |
| [931. Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/) | `O(n²)` | `O(n)` | [Notes](continuation-921-940.md) |
| [932. Beautiful Array](https://leetcode.com/problems/beautiful-array/) | `O(n)` | `O(n)` | [Notes](continuation-921-940.md) |
| [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | `O(1) amortized per ping` | `O(w)` | [Notes](continuation-921-940.md) |
| [934. Shortest Bridge](https://leetcode.com/problems/shortest-bridge/) | `O(n²)` | `O(n²)` | [Notes](continuation-921-940.md) |
| [935. Knight Dialer](https://leetcode.com/problems/knight-dialer/) | `O(n)` | `O(1)` | [Notes](continuation-921-940.md) |
| [936. Stamping The Sequence](https://leetcode.com/problems/stamping-the-sequence/) | `O(nm)` | `O(nm)` | [Notes](continuation-921-940.md) |
| [937. Reorder Data in Log Files](https://leetcode.com/problems/reorder-data-in-log-files/) | `O(L log n)` | `O(L)` | [Notes](continuation-921-940.md) |
| [938. Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | `O(n)` | `O(h)` | [Notes](continuation-921-940.md) |
| [939. Minimum Area Rectangle](https://leetcode.com/problems/minimum-area-rectangle/) | `O(n²)` | `O(n²)` | [Notes](continuation-921-940.md) |
| [940. Distinct Subsequences II](https://leetcode.com/problems/distinct-subsequences-ii/) | `O(n)` | `O(1) fixed alphabet` | [Notes](continuation-921-940.md) |
| [941. Valid Mountain Array](https://leetcode.com/problems/valid-mountain-array/) | `O(n)` | `O(1)` | [Notes](continuation-941-960.md) |
| [942. DI String Match](https://leetcode.com/problems/di-string-match/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-941-960.md) |
| [943. Find the Shortest Superstring](https://leetcode.com/problems/find-the-shortest-superstring/) | `O(n²·2ⁿ+n²L²)` | `O(n·2ⁿ)` | [Notes](continuation-941-960.md) |
| [944. Delete Columns to Make Sorted](https://leetcode.com/problems/delete-columns-to-make-sorted/) | `O(nm)` | `O(n)` | [Notes](continuation-941-960.md) |
| [945. Minimum Increment to Make Array Unique](https://leetcode.com/problems/minimum-increment-to-make-array-unique/) | `O(n log n)` | `O(n)` | [Notes](continuation-941-960.md) |
| [946. Validate Stack Sequences](https://leetcode.com/problems/validate-stack-sequences/) | `O(n)` | `O(n)` | [Notes](continuation-941-960.md) |
| [947. Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/) | `O(n log n) amortized bound` | `O(n)` | [Notes](continuation-941-960.md) |
| [948. Bag of Tokens](https://leetcode.com/problems/bag-of-tokens/) | `O(n log n)` | `O(n)` | [Notes](continuation-941-960.md) |
| [949. Largest Time for Given Digits](https://leetcode.com/problems/largest-time-for-given-digits/) | `O(1)` | `O(1)` | [Notes](continuation-941-960.md) |
| [950. Reveal Cards In Increasing Order](https://leetcode.com/problems/reveal-cards-in-increasing-order/) | `O(n log n)` | `O(n)` | [Notes](continuation-941-960.md) |
| [951. Flip Equivalent Binary Trees](https://leetcode.com/problems/flip-equivalent-binary-trees/) | `O(n) for unique node values` | `O(h)` | [Notes](continuation-941-960.md) |
| [952. Largest Component Size by Common Factor](https://leetcode.com/problems/largest-component-size-by-common-factor/) | `O(n√M + √M log log M) bound` | `O(n+M) bound` | [Notes](continuation-941-960.md) |
| [953. Verifying an Alien Dictionary](https://leetcode.com/problems/verifying-an-alien-dictionary/) | `O(L)` | `O(1)` | [Notes](continuation-941-960.md) |
| [954. Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs/) | `O(n log n)` | `O(n)` | [Notes](continuation-941-960.md) |
| [955. Delete Columns to Make Sorted II](https://leetcode.com/problems/delete-columns-to-make-sorted-ii/) | `O(nm)` | `O(n)` | [Notes](continuation-941-960.md) |
| [956. Tallest Billboard](https://leetcode.com/problems/tallest-billboard/) | `O(nS)` | `O(S)` | [Notes](continuation-941-960.md) |
| [957. Prison Cells After N Days](https://leetcode.com/problems/prison-cells-after-n-days/) | `O(2⁸)` | `O(2⁸)` | [Notes](continuation-941-960.md) |
| [958. Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree/) | `O(n)` | `O(n)` | [Notes](continuation-941-960.md) |
| [959. Regions Cut By Slashes](https://leetcode.com/problems/regions-cut-by-slashes/) | `O(n²)` | `O(n²)` | [Notes](continuation-941-960.md) |
| [960. Delete Columns to Make Sorted III](https://leetcode.com/problems/delete-columns-to-make-sorted-iii/) | `O(nm²)` | `O(m)` | [Notes](continuation-941-960.md) |
| [961. N-Repeated Element in Size 2N Array](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/) | `O(n)` | `O(n)` | [Notes](continuation-961-980.md) |
| [962. Maximum Width Ramp](https://leetcode.com/problems/maximum-width-ramp/) | `O(n)` | `O(n)` | [Notes](continuation-961-980.md) |
| [963. Minimum Area Rectangle II](https://leetcode.com/problems/minimum-area-rectangle-ii/) | `O(n⁴) worst-case bound` | `O(n²)` | [Notes](continuation-961-980.md) |
| [964. Least Operators to Express Number](https://leetcode.com/problems/least-operators-to-express-number/) | `O(logₓ target) states` | `O(logₓ target)` | [Notes](continuation-961-980.md) |
| [965. Univalued Binary Tree](https://leetcode.com/problems/univalued-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-961-980.md) |
| [966. Vowel Spellchecker](https://leetcode.com/problems/vowel-spellchecker/) | `O(L)` | `O(L)` | [Notes](continuation-961-980.md) |
| [967. Numbers With Same Consecutive Differences](https://leetcode.com/problems/numbers-with-same-consecutive-differences/) | `O(2ⁿ) output-sensitive bound` | `O(2ⁿ)` | [Notes](continuation-961-980.md) |
| [968. Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/) | `O(n)` | `O(n)` | [Notes](continuation-961-980.md) |
| [969. Pancake Sorting](https://leetcode.com/problems/pancake-sorting/) | `O(n²)` | `O(n)` | [Notes](continuation-961-980.md) |
| [970. Powerful Integers](https://leetcode.com/problems/powerful-integers/) | `O(PQ)` | `O(PQ)` | [Notes](continuation-961-980.md) |
| [971. Flip Binary Tree To Match Preorder Traversal](https://leetcode.com/problems/flip-binary-tree-to-match-preorder-traversal/) | `O(n)` | `O(h)` | [Notes](continuation-961-980.md) |
| [972. Equal Rational Numbers](https://leetcode.com/problems/equal-rational-numbers/) | `O(L) parsing plus integer arithmetic` | `O(L)` | [Notes](continuation-961-980.md) |
| [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | `O(n log k) when k>1` | `O(k)` | [Notes](continuation-961-980.md) |
| [974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | `O(n)` | `O(min(n,k))` | [Notes](continuation-961-980.md) |
| [975. Odd Even Jump](https://leetcode.com/problems/odd-even-jump/) | `O(n log n)` | `O(n)` | [Notes](continuation-961-980.md) |
| [976. Largest Perimeter Triangle](https://leetcode.com/problems/largest-perimeter-triangle/) | `O(n log n)` | `O(n)` | [Notes](continuation-961-980.md) |
| [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | `O(n)` | `O(n) including output` | [Notes](continuation-961-980.md) |
| [978. Longest Turbulent Subarray](https://leetcode.com/problems/longest-turbulent-subarray/) | `O(n)` | `O(1)` | [Notes](continuation-961-980.md) |
| [979. Distribute Coins in Binary Tree](https://leetcode.com/problems/distribute-coins-in-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-961-980.md) |
| [980. Unique Paths III](https://leetcode.com/problems/unique-paths-iii/) | `O(4ᵛ) bound` | `O(v)` | [Notes](continuation-961-980.md) |
| [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | `O(1) amortized set; O(log q) get` | `O(q)` | [Notes](continuation-981-1000.md) |
| [982. Triples with Bitwise AND Equal To Zero](https://leetcode.com/problems/triples-with-bitwise-and-equal-to-zero/) | `O(n+b·2ᵇ)` | `O(2ᵇ)` | [Notes](continuation-981-1000.md) |
| [983. Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets/) | `O(n log n)` | `O(n)` | [Notes](continuation-981-1000.md) |
| [984. String Without AAA or BBB](https://leetcode.com/problems/string-without-aaa-or-bbb/) | `O(a+b)` | `O(a+b) including output` | [Notes](continuation-981-1000.md) |
| [985. Sum of Even Numbers After Queries](https://leetcode.com/problems/sum-of-even-numbers-after-queries/) | `O(n+q)` | `O(1) excluding output` | [Notes](continuation-981-1000.md) |
| [986. Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | `O(n+m)` | `O(1) excluding output` | [Notes](continuation-981-1000.md) |
| [987. Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | `O(n log n)` | `O(n)` | [Notes](continuation-981-1000.md) |
| [988. Smallest String Starting From Leaf](https://leetcode.com/problems/smallest-string-starting-from-leaf/) | `O(n+sum of leaf depths)` | `O(h)` | [Notes](continuation-981-1000.md) |
| [989. Add to Array-Form of Integer](https://leetcode.com/problems/add-to-array-form-of-integer/) | `O(n+log k)` | `O(n+log k) including output` | [Notes](continuation-981-1000.md) |
| [990. Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | `O(q) for fixed alphabet` | `O(1)` | [Notes](continuation-981-1000.md) |
| [991. Broken Calculator](https://leetcode.com/problems/broken-calculator/) | `O(log target)` | `O(1)` | [Notes](continuation-981-1000.md) |
| [992. Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/) | `O(n)` | `O(k)` | [Notes](continuation-981-1000.md) |
| [993. Cousins in Binary Tree](https://leetcode.com/problems/cousins-in-binary-tree/) | `O(n)` | `O(w)` | [Notes](continuation-981-1000.md) |
| [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | `O(mn)` | `O(mn)` | [Notes](continuation-981-1000.md) |
| [995. Minimum Number of K Consecutive Bit Flips](https://leetcode.com/problems/minimum-number-of-k-consecutive-bit-flips/) | `O(n)` | `O(n)` | [Notes](continuation-981-1000.md) |
| [996. Number of Squareful Arrays](https://leetcode.com/problems/number-of-squareful-arrays/) | `O(sv²) bound` | `O(sv) bound` | [Notes](continuation-981-1000.md) |
| [997. Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/) | `O(n+q)` | `O(n)` | [Notes](continuation-981-1000.md) |
| [998. Maximum Binary Tree II](https://leetcode.com/problems/maximum-binary-tree-ii/) | `O(h)` | `O(1)` | [Notes](continuation-981-1000.md) |
| [999. Available Captures for Rook](https://leetcode.com/problems/available-captures-for-rook/) | `O(1) on fixed board` | `O(1)` | [Notes](continuation-981-1000.md) |
| [1000. Minimum Cost to Merge Stones](https://leetcode.com/problems/minimum-cost-to-merge-stones/) | `O(n³/(k-1))` | `O(n²)` | [Notes](continuation-981-1000.md) |

## 1001-1100

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1001. Grid Illumination](https://leetcode.com/problems/grid-illumination/) | `O(l+q) expected` | `O(l)` | [Notes](continuation-1001-1020.md) |
| [1002. Find Common Characters](https://leetcode.com/problems/find-common-characters/) | `O(total text length)` | `O(number of words) for the input slice` | [Notes](continuation-1001-1020.md) |
| [1003. Check If Word Is Valid After Substitutions](https://leetcode.com/problems/check-if-word-is-valid-after-substitutions/) | `O(n)` | `O(n)` | [Notes](continuation-1001-1020.md) |
| [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | `O(n)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1005. Maximize Sum Of Array After K Negations](https://leetcode.com/problems/maximize-sum-of-array-after-k-negations/) | `O(n log n)` | `O(n) for sort` | [Notes](continuation-1001-1020.md) |
| [1006. Clumsy Factorial](https://leetcode.com/problems/clumsy-factorial/) | `O(n)` | `O(n)` | [Notes](continuation-1001-1020.md) |
| [1007. Minimum Domino Rotations For Equal Row](https://leetcode.com/problems/minimum-domino-rotations-for-equal-row/) | `O(n)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1008. Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | `O(n)` | `O(h)` | [Notes](continuation-1001-1020.md) |
| [1009. Complement of Base 10 Integer](https://leetcode.com/problems/complement-of-base-10-integer/) | `O(1) bounded integer` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1010. Pairs of Songs With Total Durations Divisible by 60](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/) | `O(n)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | `O(n log sum)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1012. Numbers With Repeated Digits](https://leetcode.com/problems/numbers-with-repeated-digits/) | `O(d²)` | `O(d)` | [Notes](continuation-1001-1020.md) |
| [1013. Partition Array Into Three Parts With Equal Sum](https://leetcode.com/problems/partition-array-into-three-parts-with-equal-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1014. Best Sightseeing Pair](https://leetcode.com/problems/best-sightseeing-pair/) | `O(n)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1015. Smallest Integer Divisible by K](https://leetcode.com/problems/smallest-integer-divisible-by-k/) | `O(k)` | `O(1)` | [Notes](continuation-1001-1020.md) |
| [1016. Binary String With Substrings Representing 1 To N](https://leetcode.com/problems/binary-string-with-substrings-representing-1-to-n/) | `O(m log n)` | `O(m log n)` | [Notes](continuation-1001-1020.md) |
| [1017. Convert to Base -2](https://leetcode.com/problems/convert-to-base-2/) | `O(log n)` | `O(log n) including output` | [Notes](continuation-1001-1020.md) |
| [1018. Binary Prefix Divisible By 5](https://leetcode.com/problems/binary-prefix-divisible-by-5/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1001-1020.md) |
| [1019. Next Greater Node In Linked List](https://leetcode.com/problems/next-greater-node-in-linked-list/) | `O(n)` | `O(n)` | [Notes](continuation-1001-1020.md) |
| [1020. Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | `O(mn)` | `O(mn)` | [Notes](continuation-1001-1020.md) |
| [1021. Remove Outermost Parentheses](https://leetcode.com/problems/remove-outermost-parentheses/) | `O(n)` | `O(n) output` | [Notes](continuation-1021-1040.md) |
| [1022. Sum of Root To Leaf Binary Numbers](https://leetcode.com/problems/sum-of-root-to-leaf-binary-numbers/) | `O(n)` | `O(h)` | [Notes](continuation-1021-1040.md) |
| [1023. Camelcase Matching](https://leetcode.com/problems/camelcase-matching/) | `O(total query length)` | `O(1) excluding output` | [Notes](continuation-1021-1040.md) |
| [1024. Video Stitching](https://leetcode.com/problems/video-stitching/) | `O(n log n)` | `O(n) for sort` | [Notes](continuation-1021-1040.md) |
| [1025. Divisor Game](https://leetcode.com/problems/divisor-game/) | `O(1)` | `O(1)` | [Notes](continuation-1021-1040.md) |
| [1026. Maximum Difference Between Node and Ancestor](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/) | `O(n)` | `O(h)` | [Notes](continuation-1021-1040.md) |
| [1027. Longest Arithmetic Subsequence](https://leetcode.com/problems/longest-arithmetic-subsequence/) | `O(n²)` | `O(n·min(n,V))` | [Notes](continuation-1021-1040.md) |
| [1028. Recover a Tree From Preorder Traversal](https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/) | `O(n)` | `O(h)` | [Notes](continuation-1021-1040.md) |
| [1029. Two City Scheduling](https://leetcode.com/problems/two-city-scheduling/) | `O(n log n)` | `O(n)` | [Notes](continuation-1021-1040.md) |
| [1030. Matrix Cells in Distance Order](https://leetcode.com/problems/matrix-cells-in-distance-order/) | `O(rc)` | `O(rc) including output` | [Notes](continuation-1021-1040.md) |
| [1031. Maximum Sum of Two Non-Overlapping Subarrays](https://leetcode.com/problems/maximum-sum-of-two-non-overlapping-subarrays/) | `O(n)` | `O(n)` | [Notes](continuation-1021-1040.md) |
| [1032. Stream of Characters](https://leetcode.com/problems/stream-of-characters/) | `O(L) per query` | `O(total word length)` | [Notes](continuation-1021-1040.md) |
| [1033. Moving Stones Until Consecutive](https://leetcode.com/problems/moving-stones-until-consecutive/) | `O(1)` | `O(1)` | [Notes](continuation-1021-1040.md) |
| [1034. Coloring A Border](https://leetcode.com/problems/coloring-a-border/) | `O(mn)` | `O(mn)` | [Notes](continuation-1021-1040.md) |
| [1035. Uncrossed Lines](https://leetcode.com/problems/uncrossed-lines/) | `O(mn)` | `O(min(m,n))` | [Notes](continuation-1021-1040.md) |
| [1036. Escape a Large Maze](https://leetcode.com/problems/escape-a-large-maze/) | `O(b²)` | `O(b²)` | [Notes](continuation-1021-1040.md) |
| [1037. Valid Boomerang](https://leetcode.com/problems/valid-boomerang/) | `O(1)` | `O(1)` | [Notes](continuation-1021-1040.md) |
| [1038. Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | `O(n)` | `O(h)` | [Notes](continuation-1021-1040.md) |
| [1039. Minimum Score Triangulation of Polygon](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/) | `O(n³)` | `O(n²)` | [Notes](continuation-1021-1040.md) |
| [1040. Moving Stones Until Consecutive II](https://leetcode.com/problems/moving-stones-until-consecutive-ii/) | `O(n log n)` | `O(n) for sort` | [Notes](continuation-1021-1040.md) |
| [1041. Robot Bounded In Circle](https://leetcode.com/problems/robot-bounded-in-circle/) | `O(n)` | `O(1)` | [Notes](continuation-1041-1060.md) |
| [1042. Flower Planting With No Adjacent](https://leetcode.com/problems/flower-planting-with-no-adjacent/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-1041-1060.md) |
| [1043. Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum/) | `O(nk)` | `O(n)` | [Notes](continuation-1041-1060.md) |
| [1044. Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/) | `O(n log² n)` | `O(n)` | [Notes](continuation-1041-1060.md) |
| [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | `O(n log n)` | `O(n)` | [Notes](continuation-1041-1060.md) |
| [1047. Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | `O(n)` | `O(n)` | [Notes](continuation-1041-1060.md) |
| [1048. Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | `O(nL² + n log n)` | `O(nL)` | [Notes](continuation-1041-1060.md) |
| [1049. Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | `O(nS/w)` | `O(S/w)` | [Notes](continuation-1041-1060.md) |
| [1051. Height Checker](https://leetcode.com/problems/height-checker/) | `O(n log n)` | `O(n)` | [Notes](continuation-1041-1060.md) |
| [1052. Grumpy Bookstore Owner](https://leetcode.com/problems/grumpy-bookstore-owner/) | `O(n)` | `O(1)` | [Notes](continuation-1041-1060.md) |
| [1053. Previous Permutation With One Swap](https://leetcode.com/problems/previous-permutation-with-one-swap/) | `O(n)` | `O(1)` | [Notes](continuation-1041-1060.md) |
| [1054. Distant Barcodes](https://leetcode.com/problems/distant-barcodes/) | `O(n+v log v)` | `O(n+v)` | [Notes](continuation-1041-1060.md) |
| [1061. Lexicographically Smallest Equivalent String](https://leetcode.com/problems/lexicographically-smallest-equivalent-string/) | `O(n+m) on fixed alphabet` | `O(len(baseStr)) for joining characters` | [Notes](continuation-1061-1080.md) |
| [1071. Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-1061-1080.md) |
| [1072. Flip Columns For Maximum Number of Equal Rows](https://leetcode.com/problems/flip-columns-for-maximum-number-of-equal-rows/) | `O(mn)` | `O(mn)` | [Notes](continuation-1061-1080.md) |
| [1073. Adding Two Negabinary Numbers](https://leetcode.com/problems/adding-two-negabinary-numbers/) | `O(n+m)` | `O(n+m) including output` | [Notes](continuation-1061-1080.md) |
| [1074. Number of Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/) | `O(min(m,n)²·max(m,n))` | `O(mn) if transposed` | [Notes](continuation-1061-1080.md) |
| [1078. Occurrences After Bigram](https://leetcode.com/problems/occurrences-after-bigram/) | `O(n)` | `O(n)` | [Notes](continuation-1061-1080.md) |
| [1079. Letter Tile Possibilities](https://leetcode.com/problems/letter-tile-possibilities/) | `O(k·P)` | `O(k+n)` | [Notes](continuation-1061-1080.md) |
| [1080. Insufficient Nodes in Root to Leaf Paths](https://leetcode.com/problems/insufficient-nodes-in-root-to-leaf-paths/) | `O(n)` | `O(h)` | [Notes](continuation-1061-1080.md) |
| [1081. Smallest Subsequence of Distinct Characters](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/) | `O(n)` | `O(1) for fixed alphabet` | [Notes](continuation-1081-1100.md) |
| [1089. Duplicate Zeros](https://leetcode.com/problems/duplicate-zeros/) | `O(n)` | `O(1)` | [Notes](continuation-1081-1100.md) |
| [1090. Largest Values From Labels](https://leetcode.com/problems/largest-values-from-labels/) | `O(n log n)` | `O(n)` | [Notes](continuation-1081-1100.md) |
| [1091. Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | `O(n²)` | `O(n²)` | [Notes](continuation-1081-1100.md) |
| [1092. Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/) | `O(mn)` | `O(mn)` | [Notes](continuation-1081-1100.md) |
| [1093. Statistics from a Large Sample](https://leetcode.com/problems/statistics-from-a-large-sample/) | `O(256)` | `O(1)` | [Notes](continuation-1081-1100.md) |
| [1094. Car Pooling](https://leetcode.com/problems/car-pooling/) | `O(n+U)` | `O(U)` | [Notes](continuation-1081-1100.md) |
| [1095. Find in Mountain Array](https://leetcode.com/problems/find-in-mountain-array/) | `O(log n)` | `O(log n)` | [Notes](continuation-1081-1100.md) |
| [1096. Brace Expansion II](https://leetcode.com/problems/brace-expansion-ii/) | `O(n·R·C) output-sensitive upper bound` | `Output-sensitive` | [Notes](continuation-1081-1100.md) |

## 1101-1200

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1103. Distribute Candies to People](https://leetcode.com/problems/distribute-candies-to-people/) | `O(sqrt(c)+p)` | `O(p) output` | [Notes](continuation-1101-1120.md) |
| [1104. Path In Zigzag Labelled Binary Tree](https://leetcode.com/problems/path-in-zigzag-labelled-binary-tree/) | `O(log label)` | `O(log label) output` | [Notes](continuation-1101-1120.md) |
| [1105. Filling Bookcase Shelves](https://leetcode.com/problems/filling-bookcase-shelves/) | `O(n²)` | `O(n)` | [Notes](continuation-1101-1120.md) |
| [1106. Parsing A Boolean Expression](https://leetcode.com/problems/parsing-a-boolean-expression/) | `O(n)` | `O(n)` | [Notes](continuation-1101-1120.md) |
| [1108. Defanging an IP Address](https://leetcode.com/problems/defanging-an-ip-address/) | `O(n)` | `O(n) output` | [Notes](continuation-1101-1120.md) |
| [1109. Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | `O(n+q)` | `O(n)` | [Notes](continuation-1101-1120.md) |
| [1110. Delete Nodes And Return Forest](https://leetcode.com/problems/delete-nodes-and-return-forest/) | `O(n+d)` | `O(n+d)` | [Notes](continuation-1101-1120.md) |
| [1111. Maximum Nesting Depth of Two Valid Parentheses Strings](https://leetcode.com/problems/maximum-nesting-depth-of-two-valid-parentheses-strings/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1101-1120.md) |
| [1114. Print in Order](https://leetcode.com/problems/print-in-order/) | `O(1) per call` | `O(1)` | [Notes](continuation-1101-1120.md) |
| [1115. Print FooBar Alternately](https://leetcode.com/problems/print-foobar-alternately/) | `O(n) callback calls` | `O(1)` | [Notes](continuation-1101-1120.md) |
| [1116. Print Zero Even Odd](https://leetcode.com/problems/print-zero-even-odd/) | `O(n) callback calls` | `O(1)` | [Notes](continuation-1101-1120.md) |
| [1117. Building H2O](https://leetcode.com/problems/building-h2o/) | `O(1) per callback` | `O(1)` | [Notes](continuation-1101-1120.md) |
| [1122. Relative Sort Array](https://leetcode.com/problems/relative-sort-array/) | `O(n+m+V)` | `O(V)` | [Notes](continuation-1121-1140.md) |
| [1123. Lowest Common Ancestor of Deepest Leaves](https://leetcode.com/problems/lowest-common-ancestor-of-deepest-leaves/) | `O(n)` | `O(n)` | [Notes](continuation-1121-1140.md) |
| [1124. Longest Well-Performing Interval](https://leetcode.com/problems/longest-well-performing-interval/) | `O(n)` | `O(n)` | [Notes](continuation-1121-1140.md) |
| [1125. Smallest Sufficient Team](https://leetcode.com/problems/smallest-sufficient-team/) | `O(p·2^s)` | `O(2^s)` | [Notes](continuation-1121-1140.md) |
| [1128. Number of Equivalent Domino Pairs](https://leetcode.com/problems/number-of-equivalent-domino-pairs/) | `O(n)` | `O(1) fixed values` | [Notes](continuation-1121-1140.md) |
| [1129. Shortest Path with Alternating Colors](https://leetcode.com/problems/shortest-path-with-alternating-colors/) | `O(n+e)` | `O(n+e)` | [Notes](continuation-1121-1140.md) |
| [1130. Minimum Cost Tree From Leaf Values](https://leetcode.com/problems/minimum-cost-tree-from-leaf-values/) | `O(n)` | `O(n)` | [Notes](continuation-1121-1140.md) |
| [1131. Maximum of Absolute Value Expression](https://leetcode.com/problems/maximum-of-absolute-value-expression/) | `O(n)` | `O(1)` | [Notes](continuation-1121-1140.md) |
| [1137. N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) | `O(n)` | `O(1)` | [Notes](continuation-1121-1140.md) |
| [1138. Alphabet Board Path](https://leetcode.com/problems/alphabet-board-path/) | `O(n)` | `O(n) output` | [Notes](continuation-1121-1140.md) |
| [1139. Largest 1-Bordered Square](https://leetcode.com/problems/largest-1-bordered-square/) | `O(mn·min(m,n))` | `O(mn)` | [Notes](continuation-1121-1140.md) |
| [1140. Stone Game II](https://leetcode.com/problems/stone-game-ii/) | `O(n³)` | `O(n²)` | [Notes](continuation-1121-1140.md) |
| [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | `O(mn)` | `O(min(m,n))` | [Notes](continuation-1141-1160.md) |
| [1144. Decrease Elements To Make Array Zigzag](https://leetcode.com/problems/decrease-elements-to-make-array-zigzag/) | `O(n)` | `O(1)` | [Notes](continuation-1141-1160.md) |
| [1145. Binary Tree Coloring Game](https://leetcode.com/problems/binary-tree-coloring-game/) | `O(n)` | `O(n)` | [Notes](continuation-1141-1160.md) |
| [1146. Snapshot Array](https://leetcode.com/problems/snapshot-array/) | `O(1) amortized set/snap; O(log q) get` | `O(n+q)` | [Notes](continuation-1141-1160.md) |
| [1147. Longest Chunked Palindrome Decomposition](https://leetcode.com/problems/longest-chunked-palindrome-decomposition/) | `O(n²) worst case` | `O(n) slice storage` | [Notes](continuation-1141-1160.md) |
| [1154. Day of the Year](https://leetcode.com/problems/day-of-the-year/) | `O(1)` | `O(1)` | [Notes](continuation-1141-1160.md) |
| [1155. Number of Dice Rolls With Target Sum](https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/) | `O(ntarget)` | `O(target)` | [Notes](continuation-1141-1160.md) |
| [1156. Swap For Longest Repeated Character Substring](https://leetcode.com/problems/swap-for-longest-repeated-character-substring/) | `O(n)` | `O(n)` | [Notes](continuation-1141-1160.md) |
| [1157. Online Majority Element In Subarray](https://leetcode.com/problems/online-majority-element-in-subarray/) | `O(n) build; O(log n) query` | `O(n)` | [Notes](continuation-1141-1160.md) |
| [1160. Find Words That Can Be Formed by Characters](https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/) | `O(total characters)` | `O(1) fixed alphabet` | [Notes](continuation-1141-1160.md) |
| [1161. Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | `O(n)` | `O(w)` | [Notes](continuation-1161-1180.md) |
| [1162. As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/) | `O(n²)` | `O(n²)` | [Notes](continuation-1161-1180.md) |
| [1163. Last Substring in Lexicographical Order](https://leetcode.com/problems/last-substring-in-lexicographical-order/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1161-1180.md) |
| [1169. Invalid Transactions](https://leetcode.com/problems/invalid-transactions/) | `O(n²) worst case` | `O(n)` | [Notes](continuation-1161-1180.md) |
| [1170. Compare Strings by Frequency of the Smallest Character](https://leetcode.com/problems/compare-strings-by-frequency-of-the-smallest-character/) | `O(total characters + 10)` | `O(1) excluding output` | [Notes](continuation-1161-1180.md) |
| [1171. Remove Zero Sum Consecutive Nodes from Linked List](https://leetcode.com/problems/remove-zero-sum-consecutive-nodes-from-linked-list/) | `O(n)` | `O(n)` | [Notes](continuation-1161-1180.md) |
| [1172. Dinner Plate Stacks](https://leetcode.com/problems/dinner-plate-stacks/) | `O(log n) amortized` | `O(n)` | [Notes](continuation-1161-1180.md) |
| [1175. Prime Arrangements](https://leetcode.com/problems/prime-arrangements/) | `O(n log log n)` | `O(n)` | [Notes](continuation-1161-1180.md) |
| [1177. Can Make Palindrome from Substring](https://leetcode.com/problems/can-make-palindrome-from-substring/) | `O(n+q)` | `O(n)` | [Notes](continuation-1161-1180.md) |
| [1178. Number of Valid Words for Each Puzzle](https://leetcode.com/problems/number-of-valid-words-for-each-puzzle/) | `O(total word length + 64q)` | `O(number of masks)` | [Notes](continuation-1161-1180.md) |
| [1184. Distance Between Bus Stops](https://leetcode.com/problems/distance-between-bus-stops/) | `O(n)` | `O(1)` | [Notes](continuation-1181-1200.md) |
| [1185. Day of the Week](https://leetcode.com/problems/day-of-the-week/) | `O(1)` | `O(1)` | [Notes](continuation-1181-1200.md) |
| [1186. Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/) | `O(n)` | `O(n) for the input slice` | [Notes](continuation-1181-1200.md) |
| [1187. Make Array Strictly Increasing](https://leetcode.com/problems/make-array-strictly-increasing/) | `O(nm log m)` | `O(m)` | [Notes](continuation-1181-1200.md) |
| [1189. Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/) | `O(n)` | `O(1)` | [Notes](continuation-1181-1200.md) |
| [1190. Reverse Substrings Between Each Pair of Parentheses](https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/) | `O(n)` | `O(n)` | [Notes](continuation-1181-1200.md) |
| [1191. K-Concatenation Maximum Sum](https://leetcode.com/problems/k-concatenation-maximum-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1181-1200.md) |
| [1192. Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | `O(n+e)` | `O(n+e)` | [Notes](continuation-1181-1200.md) |
| [1195. Fizz Buzz Multithreaded](https://leetcode.com/problems/fizz-buzz-multithreaded/) | `O(n) callback calls` | `O(1)` | [Notes](continuation-1181-1200.md) |
| [1200. Minimum Absolute Difference](https://leetcode.com/problems/minimum-absolute-difference/) | `O(n log n)` | `O(n) for sorting/output` | [Notes](continuation-1181-1200.md) |

## 1201-1300

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1201. Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) | `O(log answer)` | `O(1)` | [Notes](continuation-1201-1220.md) |
| [1202. Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/) | `O(n log n+p alpha(n))` | `O(n)` | [Notes](continuation-1201-1220.md) |
| [1203. Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/) | `O(n+m+e)` | `O(n+m+e)` | [Notes](continuation-1201-1220.md) |
| [1206. Design Skiplist](https://leetcode.com/problems/design-skiplist/) | `O(log n) expected operations` | `O(n) expected` | [Notes](continuation-1201-1220.md) |
| [1207. Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences/) | `O(n)` | `O(n)` | [Notes](continuation-1201-1220.md) |
| [1208. Get Equal Substrings Within Budget](https://leetcode.com/problems/get-equal-substrings-within-budget/) | `O(n)` | `O(1)` | [Notes](continuation-1201-1220.md) |
| [1209. Remove All Adjacent Duplicates in String II](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/) | `O(n)` | `O(n)` | [Notes](continuation-1201-1220.md) |
| [1210. Minimum Moves to Reach Target with Rotations](https://leetcode.com/problems/minimum-moves-to-reach-target-with-rotations/) | `O(n²)` | `O(n²)` | [Notes](continuation-1201-1220.md) |
| [1217. Minimum Cost to Move Chips to The Same Position](https://leetcode.com/problems/minimum-cost-to-move-chips-to-the-same-position/) | `O(n)` | `O(1)` | [Notes](continuation-1201-1220.md) |
| [1218. Longest Arithmetic Subsequence of Given Difference](https://leetcode.com/problems/longest-arithmetic-subsequence-of-given-difference/) | `O(n) expected` | `O(n)` | [Notes](continuation-1201-1220.md) |
| [1219. Path with Maximum Gold](https://leetcode.com/problems/path-with-maximum-gold/) | `O(g·3^g) worst case` | `O(g)` | [Notes](continuation-1201-1220.md) |
| [1220. Count Vowels Permutation](https://leetcode.com/problems/count-vowels-permutation/) | `O(n)` | `O(1)` | [Notes](continuation-1201-1220.md) |
| [1221. Split a String in Balanced Strings](https://leetcode.com/problems/split-a-string-in-balanced-strings/) | `O(n)` | `O(1)` | [Notes](continuation-1221-1240.md) |
| [1222. Queens That Can Attack the King](https://leetcode.com/problems/queens-that-can-attack-the-king/) | `O(1) fixed board` | `O(1)` | [Notes](continuation-1221-1240.md) |
| [1223. Dice Roll Simulation](https://leetcode.com/problems/dice-roll-simulation/) | `O(n·sum rollMax)` | `O(sum rollMax)` | [Notes](continuation-1221-1240.md) |
| [1224. Maximum Equal Frequency](https://leetcode.com/problems/maximum-equal-frequency/) | `O(n)` | `O(n)` | [Notes](continuation-1221-1240.md) |
| [1226. The Dining Philosophers](https://leetcode.com/problems/the-dining-philosophers/) | `O(1) per meal excluding wait` | `O(1)` | [Notes](continuation-1221-1240.md) |
| [1227. Airplane Seat Assignment Probability](https://leetcode.com/problems/airplane-seat-assignment-probability/) | `O(1)` | `O(1)` | [Notes](continuation-1221-1240.md) |
| [1232. Check If It Is a Straight Line](https://leetcode.com/problems/check-if-it-is-a-straight-line/) | `O(n)` | `O(1)` | [Notes](continuation-1221-1240.md) |
| [1233. Remove Sub-Folders from the Filesystem](https://leetcode.com/problems/remove-sub-folders-from-the-filesystem/) | `O(nL log n)` | `O(n)` | [Notes](continuation-1221-1240.md) |
| [1234. Replace the Substring for Balanced String](https://leetcode.com/problems/replace-the-substring-for-balanced-string/) | `O(n)` | `O(1)` | [Notes](continuation-1221-1240.md) |
| [1235. Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | `O(n log n)` | `O(n)` | [Notes](continuation-1221-1240.md) |
| [1237. Find Positive Integer Solution for a Given Equation](https://leetcode.com/problems/find-positive-integer-solution-for-a-given-equation/) | `O(1000) oracle calls` | `O(1) excluding output` | [Notes](continuation-1221-1240.md) |
| [1238. Circular Permutation in Binary Representation](https://leetcode.com/problems/circular-permutation-in-binary-representation/) | `O(2^n)` | `O(1) excluding output` | [Notes](continuation-1221-1240.md) |
| [1239. Maximum Length of a Concatenated String with Unique Characters](https://leetcode.com/problems/maximum-length-of-a-concatenated-string-with-unique-characters/) | `O(2^n·n) bound` | `O(2^n)` | [Notes](continuation-1221-1240.md) |
| [1240. Tiling a Rectangle with the Fewest Squares](https://leetcode.com/problems/tiling-a-rectangle-with-the-fewest-squares/) | `Exponential worst case` | `Exponential memo` | [Notes](continuation-1221-1240.md) |
| [1247. Minimum Swaps to Make Strings Equal](https://leetcode.com/problems/minimum-swaps-to-make-strings-equal/) | `O(n)` | `O(1)` | [Notes](continuation-1241-1260.md) |
| [1248. Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/) | `O(n)` | `O(n)` | [Notes](continuation-1241-1260.md) |
| [1249. Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | `O(n)` | `O(n)` | [Notes](continuation-1241-1260.md) |
| [1250. Check If It Is a Good Array](https://leetcode.com/problems/check-if-it-is-a-good-array/) | `O(n log V)` | `O(1)` | [Notes](continuation-1241-1260.md) |
| [1252. Cells with Odd Values in a Matrix](https://leetcode.com/problems/cells-with-odd-values-in-a-matrix/) | `O(m+n+q)` | `O(m+n)` | [Notes](continuation-1241-1260.md) |
| [1253. Reconstruct a 2-Row Binary Matrix](https://leetcode.com/problems/reconstruct-a-2-row-binary-matrix/) | `O(n)` | `O(n) output` | [Notes](continuation-1241-1260.md) |
| [1254. Number of Closed Islands](https://leetcode.com/problems/number-of-closed-islands/) | `O(mn)` | `O(mn)` | [Notes](continuation-1241-1260.md) |
| [1255. Maximum Score Words Formed by Letters](https://leetcode.com/problems/maximum-score-words-formed-by-letters/) | `O(2^n·L)` | `O(nL)` | [Notes](continuation-1241-1260.md) |
| [1260. Shift 2D Grid](https://leetcode.com/problems/shift-2d-grid/) | `O(mn)` | `O(mn)` | [Notes](continuation-1241-1260.md) |
| [1261. Find Elements in a Contaminated Binary Tree](https://leetcode.com/problems/find-elements-in-a-contaminated-binary-tree/) | `O(n) initialization; O(1) query` | `O(n)` | [Notes](continuation-1261-1280.md) |
| [1262. Greatest Sum Divisible by Three](https://leetcode.com/problems/greatest-sum-divisible-by-three/) | `O(n)` | `O(1)` | [Notes](continuation-1261-1280.md) |
| [1263. Minimum Moves to Move a Box to Their Target Location](https://leetcode.com/problems/minimum-moves-to-move-a-box-to-their-target-location/) | `O((mn)^2)` | `O((mn)^2)` | [Notes](continuation-1261-1280.md) |
| [1266. Minimum Time Visiting All Points](https://leetcode.com/problems/minimum-time-visiting-all-points/) | `O(n)` | `O(n) for the input slice` | [Notes](continuation-1261-1280.md) |
| [1267. Count Servers that Communicate](https://leetcode.com/problems/count-servers-that-communicate/) | `O(mn)` | `O(m+n)` | [Notes](continuation-1261-1280.md) |
| [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | `O(p log p + q² + q log p·L)` | `O(p) excluding output` | [Notes](continuation-1261-1280.md) |
| [1269. Number of Ways to Stay in the Same Place After Some Steps](https://leetcode.com/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/) | `O(steps·min(arrLen,steps))` | `O(min(arrLen,steps))` | [Notes](continuation-1261-1280.md) |
| [1275. Find Winner on a Tic Tac Toe Game](https://leetcode.com/problems/find-winner-on-a-tic-tac-toe-game/) | `O(n)` | `O(1)` | [Notes](continuation-1261-1280.md) |
| [1276. Number of Burgers with No Waste of Ingredients](https://leetcode.com/problems/number-of-burgers-with-no-waste-of-ingredients/) | `O(1)` | `O(1)` | [Notes](continuation-1261-1280.md) |
| [1277. Count Square Submatrices with All Ones](https://leetcode.com/problems/count-square-submatrices-with-all-ones/) | `O(mn)` | `O(n)` | [Notes](continuation-1261-1280.md) |
| [1278. Palindrome Partitioning III](https://leetcode.com/problems/palindrome-partitioning-iii/) | `O(kn²)` | `O(n²)` | [Notes](continuation-1261-1280.md) |
| [1281. Subtract the Product and Sum of Digits of an Integer](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/) | `O(log n)` | `O(1)` | [Notes](continuation-1281-1300.md) |
| [1282. Group the People Given the Group Size They Belong To](https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/) | `O(n)` | `O(n)` | [Notes](continuation-1281-1300.md) |
| [1283. Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/) | `O(n log V)` | `O(1)` | [Notes](continuation-1281-1300.md) |
| [1284. Minimum Number of Flips to Convert Binary Matrix to Zero Matrix](https://leetcode.com/problems/minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix/) | `O(mn·2^(mn))` | `O(2^(mn))` | [Notes](continuation-1281-1300.md) |
| [1286. Iterator for Combination](https://leetcode.com/problems/iterator-for-combination/) | `O(k) per next` | `O(k)` | [Notes](continuation-1281-1300.md) |
| [1287. Element Appearing More Than 25% In Sorted Array](https://leetcode.com/problems/element-appearing-more-than-25-in-sorted-array/) | `O(n)` | `O(1)` | [Notes](continuation-1281-1300.md) |
| [1288. Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | `O(n log n)` | `O(n)` | [Notes](continuation-1281-1300.md) |
| [1289. Minimum Falling Path Sum II](https://leetcode.com/problems/minimum-falling-path-sum-ii/) | `O(n²)` | `O(n)` | [Notes](continuation-1281-1300.md) |
| [1290. Convert Binary Number in a Linked List to Integer](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/) | `O(n)` | `O(1)` | [Notes](continuation-1281-1300.md) |
| [1291. Sequential Digits](https://leetcode.com/problems/sequential-digits/) | `O(1)` | `O(1) output` | [Notes](continuation-1281-1300.md) |
| [1292. Maximum Side Length of a Square with Sum Less than or Equal to Threshold](https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/) | `O(mn)` | `O(mn)` | [Notes](continuation-1281-1300.md) |
| [1293. Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | `O(mnk)` | `O(mnk)` | [Notes](continuation-1281-1300.md) |
| [1295. Find Numbers with Even Number of Digits](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/) | `O(total digits)` | `O(1)` | [Notes](continuation-1281-1300.md) |
| [1296. Divide Array in Sets of K Consecutive Numbers](https://leetcode.com/problems/divide-array-in-sets-of-k-consecutive-numbers/) | `O(n log n)` | `O(n)` | [Notes](continuation-1281-1300.md) |
| [1297. Maximum Number of Occurrences of a Substring](https://leetcode.com/problems/maximum-number-of-occurrences-of-a-substring/) | `O(n·minSize)` | `O(n·minSize)` | [Notes](continuation-1281-1300.md) |
| [1298. Maximum Candies You Can Get from Boxes](https://leetcode.com/problems/maximum-candies-you-can-get-from-boxes/) | `O(n+K+B)` | `O(n)` | [Notes](continuation-1281-1300.md) |
| [1299. Replace Elements with Greatest Element on Right Side](https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/) | `O(n)` | `O(1)` | [Notes](continuation-1281-1300.md) |
| [1300. Sum of Mutated Array Closest to Target](https://leetcode.com/problems/sum-of-mutated-array-closest-to-target/) | `O(n log V)` | `O(1)` | [Notes](continuation-1281-1300.md) |

## 1301-1400

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1301. Number of Paths with Max Score](https://leetcode.com/problems/number-of-paths-with-max-score/) | `O(n²)` | `O(n²)` | [Notes](continuation-1301-1320.md) |
| [1302. Deepest Leaves Sum](https://leetcode.com/problems/deepest-leaves-sum/) | `O(n)` | `O(w)` | [Notes](continuation-1301-1320.md) |
| [1304. Find N Unique Integers Sum up to Zero](https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/) | `O(n)` | `O(n) output` | [Notes](continuation-1301-1320.md) |
| [1305. All Elements in Two Binary Search Trees](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/) | `O(n+m)` | `O(h1+h2) excluding output` | [Notes](continuation-1301-1320.md) |
| [1306. Jump Game III](https://leetcode.com/problems/jump-game-iii/) | `O(n)` | `O(n)` | [Notes](continuation-1301-1320.md) |
| [1307. Verbal Arithmetic Puzzle](https://leetcode.com/problems/verbal-arithmetic-puzzle/) | `O(10!·L) worst case` | `O(L·w)` | [Notes](continuation-1301-1320.md) |
| [1309. Decrypt String from Alphabet to Integer Mapping](https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/) | `O(n)` | `O(n) output` | [Notes](continuation-1301-1320.md) |
| [1310. XOR Queries of a Subarray](https://leetcode.com/problems/xor-queries-of-a-subarray/) | `O(n+q)` | `O(n)` | [Notes](continuation-1301-1320.md) |
| [1311. Get Watched Videos by Your Friends](https://leetcode.com/problems/get-watched-videos-by-your-friends/) | `O(n+e+v log v)` | `O(n+v)` | [Notes](continuation-1301-1320.md) |
| [1312. Minimum Insertion Steps to Make a String Palindrome](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/) | `O(n²)` | `O(n)` | [Notes](continuation-1301-1320.md) |
| [1313. Decompress Run-Length Encoded List](https://leetcode.com/problems/decompress-run-length-encoded-list/) | `O(output size)` | `O(output size)` | [Notes](continuation-1301-1320.md) |
| [1314. Matrix Block Sum](https://leetcode.com/problems/matrix-block-sum/) | `O(mn)` | `O(mn)` | [Notes](continuation-1301-1320.md) |
| [1315. Sum of Nodes with Even-Valued Grandparent](https://leetcode.com/problems/sum-of-nodes-with-even-valued-grandparent/) | `O(n)` | `O(h)` | [Notes](continuation-1301-1320.md) |
| [1316. Distinct Echo Substrings](https://leetcode.com/problems/distinct-echo-substrings/) | `O(n³) worst-case slicing` | `O(n²) worst case` | [Notes](continuation-1301-1320.md) |
| [1317. Convert Integer to the Sum of Two No-Zero Integers](https://leetcode.com/problems/convert-integer-to-the-sum-of-two-no-zero-integers/) | `O(n log n)` | `O(log n)` | [Notes](continuation-1301-1320.md) |
| [1318. Minimum Flips to Make a OR b Equal to c](https://leetcode.com/problems/minimum-flips-to-make-a-or-b-equal-to-c/) | `O(1) bounded bits` | `O(1)` | [Notes](continuation-1301-1320.md) |
| [1319. Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | `O(n+e)` | `O(n+e)` | [Notes](continuation-1301-1320.md) |
| [1320. Minimum Distance to Type a Word Using Two Fingers](https://leetcode.com/problems/minimum-distance-to-type-a-word-using-two-fingers/) | `O(26n)` | `O(26)` | [Notes](continuation-1301-1320.md) |
| [1323. Maximum 69 Number](https://leetcode.com/problems/maximum-69-number/) | `O(d)` | `O(d)` | [Notes](continuation-1321-1340.md) |
| [1324. Print Words Vertically](https://leetcode.com/problems/print-words-vertically/) | `O(nw)` | `O(nw) output` | [Notes](continuation-1321-1340.md) |
| [1325. Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value/) | `O(n)` | `O(h)` | [Notes](continuation-1321-1340.md) |
| [1326. Minimum Number of Taps to Open to Water a Garden](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/) | `O(n)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1328. Break a Palindrome](https://leetcode.com/problems/break-a-palindrome/) | `O(n)` | `O(n) output` | [Notes](continuation-1321-1340.md) |
| [1329. Sort the Matrix Diagonally](https://leetcode.com/problems/sort-the-matrix-diagonally/) | `O(mn log min(m,n))` | `O(mn)` | [Notes](continuation-1321-1340.md) |
| [1330. Reverse Subarray To Maximize Array Value](https://leetcode.com/problems/reverse-subarray-to-maximize-array-value/) | `O(n)` | `O(1)` | [Notes](continuation-1321-1340.md) |
| [1331. Rank Transform of an Array](https://leetcode.com/problems/rank-transform-of-an-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1332. Remove Palindromic Subsequences](https://leetcode.com/problems/remove-palindromic-subsequences/) | `O(n)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1333. Filter Restaurants by Vegan-Friendly, Price and Distance](https://leetcode.com/problems/filter-restaurants-by-vegan-friendly-price-and-distance/) | `O(n log n)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | `O(n³)` | `O(n²)` | [Notes](continuation-1321-1340.md) |
| [1335. Minimum Difficulty of a Job Schedule](https://leetcode.com/problems/minimum-difficulty-of-a-job-schedule/) | `O(dn²)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1337. The K Weakest Rows in a Matrix](https://leetcode.com/problems/the-k-weakest-rows-in-a-matrix/) | `O(mn+m log m)` | `O(m)` | [Notes](continuation-1321-1340.md) |
| [1338. Reduce Array Size to The Half](https://leetcode.com/problems/reduce-array-size-to-the-half/) | `O(n log n)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1339. Maximum Product of Splitted Binary Tree](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/) | `O(n)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1340. Jump Game V](https://leetcode.com/problems/jump-game-v/) | `O(n log n+nd)` | `O(n)` | [Notes](continuation-1321-1340.md) |
| [1342. Number of Steps to Reduce a Number to Zero](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/) | `O(log num)` | `O(1)` | [Notes](continuation-1341-1350.md) |
| [1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) | `O(n)` | `O(k) initial slice` | [Notes](continuation-1341-1350.md) |
| [1344. Angle Between Hands of a Clock](https://leetcode.com/problems/angle-between-hands-of-a-clock/) | `O(1)` | `O(1)` | [Notes](continuation-1341-1350.md) |
| [1345. Jump Game IV](https://leetcode.com/problems/jump-game-iv/) | `O(n)` | `O(n)` | [Notes](continuation-1341-1350.md) |
| [1346. Check If N and Its Double Exist](https://leetcode.com/problems/check-if-n-and-its-double-exist/) | `O(n)` | `O(n)` | [Notes](continuation-1341-1350.md) |
| [1347. Minimum Number of Steps to Make Two Strings Anagram](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram/) | `O(n)` | `O(1)` | [Notes](continuation-1341-1350.md) |
| [1348. Tweet Counts Per Frequency](https://leetcode.com/problems/tweet-counts-per-frequency/) | `O(n) insertion, O(b log n) query` | `O(n)` | [Notes](continuation-1341-1350.md) |
| [1349. Maximum Students Taking Exam](https://leetcode.com/problems/maximum-students-taking-exam/) | `O(m 4^n)` | `O(2^n)` | [Notes](continuation-1341-1350.md) |
| [1351. Count Negative Numbers in a Sorted Matrix](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/) | `O(m+n)` | `O(1)` | [Notes](continuation-1351-1360.md) |
| [1352. Product of the Last K Numbers](https://leetcode.com/problems/product-of-the-last-k-numbers/) | `O(1) per call` | `O(n)` | [Notes](continuation-1351-1360.md) |
| [1353. Maximum Number of Events That Can Be Attended](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended/) | `O(n log n)` | `O(n)` | [Notes](continuation-1351-1360.md) |
| [1354. Construct Target Array With Multiple Sums](https://leetcode.com/problems/construct-target-array-with-multiple-sums/) | `O(n log n + log M log n)` | `O(n)` | [Notes](continuation-1351-1360.md) |
| [1356. Sort Integers by The Number of 1 Bits](https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/) | `O(n log n)` | `O(n)` | [Notes](continuation-1351-1360.md) |
| [1357. Apply Discount Every n Orders](https://leetcode.com/problems/apply-discount-every-n-orders/) | `O(m) per bill` | `O(p)` | [Notes](continuation-1351-1360.md) |
| [1358. Number of Substrings Containing All Three Characters](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/) | `O(n)` | `O(1)` | [Notes](continuation-1351-1360.md) |
| [1359. Count All Valid Pickup and Delivery Options](https://leetcode.com/problems/count-all-valid-pickup-and-delivery-options/) | `O(n)` | `O(1)` | [Notes](continuation-1351-1360.md) |
| [1360. Number of Days Between Two Dates](https://leetcode.com/problems/number-of-days-between-two-dates/) | `O(1)` | `O(1)` | [Notes](continuation-1351-1360.md) |
| [1361. Validate Binary Tree Nodes](https://leetcode.com/problems/validate-binary-tree-nodes/) | `O(n)` | `O(n)` | [Notes](continuation-1361-1370.md) |
| [1362. Closest Divisors](https://leetcode.com/problems/closest-divisors/) | `O(sqrt n)` | `O(1)` | [Notes](continuation-1361-1370.md) |
| [1363. Largest Multiple of Three](https://leetcode.com/problems/largest-multiple-of-three/) | `O(n)` | `O(n)` | [Notes](continuation-1361-1370.md) |
| [1365. How Many Numbers Are Smaller Than the Current Number](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/) | `O(n+101)` | `O(101)` | [Notes](continuation-1361-1370.md) |
| [1366. Rank Teams by Votes](https://leetcode.com/problems/rank-teams-by-votes/) | `O(vt+t^2 log t)` | `O(t^2)` | [Notes](continuation-1361-1370.md) |
| [1367. Linked List in Binary Tree](https://leetcode.com/problems/linked-list-in-binary-tree/) | `O(N L) worst case` | `O(N+L)` | [Notes](continuation-1361-1370.md) |
| [1368. Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) | `O(mn)` | `O(mn)` | [Notes](continuation-1361-1370.md) |
| [1370. Increasing Decreasing String](https://leetcode.com/problems/increasing-decreasing-string/) | `O(n)` | `O(n) output` | [Notes](continuation-1361-1370.md) |
| [1371. Find the Longest Substring Containing Vowels in Even Counts](https://leetcode.com/problems/find-the-longest-substring-containing-vowels-in-even-counts/) | `O(n)` | `O(1)` | [Notes](continuation-1371-1380.md) |
| [1372. Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-1371-1380.md) |
| [1373. Maximum Sum BST in Binary Tree](https://leetcode.com/problems/maximum-sum-bst-in-binary-tree/) | `O(n)` | `O(n)` | [Notes](continuation-1371-1380.md) |
| [1374. Generate a String With Characters That Have Odd Counts](https://leetcode.com/problems/generate-a-string-with-characters-that-have-odd-counts/) | `O(n)` | `O(n) output` | [Notes](continuation-1371-1380.md) |
| [1375. Number of Times Binary String Is Prefix-Aligned](https://leetcode.com/problems/number-of-times-binary-string-is-prefix-aligned/) | `O(n)` | `O(1)` | [Notes](continuation-1371-1380.md) |
| [1376. Time Needed to Inform All Employees](https://leetcode.com/problems/time-needed-to-inform-all-employees/) | `O(n)` | `O(n)` | [Notes](continuation-1371-1380.md) |
| [1377. Frog Position After T Seconds](https://leetcode.com/problems/frog-position-after-t-seconds/) | `O(n)` | `O(n)` | [Notes](continuation-1371-1380.md) |
| [1379. Find a Corresponding Node of a Binary Tree in a Clone of That Tree](https://leetcode.com/problems/find-a-corresponding-node-of-a-binary-tree-in-a-clone-of-that-tree/) | `O(n)` | `O(h)` | [Notes](continuation-1371-1380.md) |
| [1380. Lucky Numbers in a Matrix](https://leetcode.com/problems/lucky-numbers-in-a-matrix/) | `O(mn)` | `O(m+n)` | [Notes](continuation-1371-1380.md) |
| [1381. Design a Stack With Increment Operation](https://leetcode.com/problems/design-a-stack-with-increment-operation/) | `O(1) per operation` | `O(maxSize)` | [Notes](continuation-1381-1390.md) |
| [1382. Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | `O(n)` | `O(n)` | [Notes](continuation-1381-1390.md) |
| [1383. Maximum Performance of a Team](https://leetcode.com/problems/maximum-performance-of-a-team/) | `O(n log n)` | `O(n)` | [Notes](continuation-1381-1390.md) |
| [1385. Find the Distance Value Between Two Arrays](https://leetcode.com/problems/find-the-distance-value-between-two-arrays/) | `O(m log n+n log n)` | `O(n) sort` | [Notes](continuation-1381-1390.md) |
| [1386. Cinema Seat Allocation](https://leetcode.com/problems/cinema-seat-allocation/) | `O(r)` | `O(r)` | [Notes](continuation-1381-1390.md) |
| [1387. Sort Integers by The Power Value](https://leetcode.com/problems/sort-integers-by-the-power-value/) | `O(s log s + transitions)` | `O(s + states)` | [Notes](continuation-1381-1390.md) |
| [1388. Pizza With 3n Slices](https://leetcode.com/problems/pizza-with-3n-slices/) | `O(n^2)` | `O(n)` | [Notes](continuation-1381-1390.md) |
| [1389. Create Target Array in the Given Order](https://leetcode.com/problems/create-target-array-in-the-given-order/) | `O(n^2)` | `O(n)` | [Notes](continuation-1381-1390.md) |
| [1390. Four Divisors](https://leetcode.com/problems/four-divisors/) | `O(n sqrt M)` | `O(1)` | [Notes](continuation-1381-1390.md) |
| [1391. Check if There is a Valid Path in a Grid](https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid/) | `O(mn)` | `O(mn)` | [Notes](continuation-1391-1400.md) |
| [1392. Longest Happy Prefix](https://leetcode.com/problems/longest-happy-prefix/) | `O(n)` | `O(n)` | [Notes](continuation-1391-1400.md) |
| [1394. Find Lucky Integer in an Array](https://leetcode.com/problems/find-lucky-integer-in-an-array/) | `O(n)` | `O(n)` | [Notes](continuation-1391-1400.md) |
| [1395. Count Number of Teams](https://leetcode.com/problems/count-number-of-teams/) | `O(n^2)` | `O(1)` | [Notes](continuation-1391-1400.md) |
| [1396. Design Underground System](https://leetcode.com/problems/design-underground-system/) | `O(1) per operation` | `O(users + routes)` | [Notes](continuation-1391-1400.md) |
| [1397. Find All Good Strings](https://leetcode.com/problems/find-all-good-strings/) | `O(26 n m)` | `O(26 m)` | [Notes](continuation-1391-1400.md) |
| [1399. Count Largest Group](https://leetcode.com/problems/count-largest-group/) | `O(n log n)` | `O(log n)` | [Notes](continuation-1391-1400.md) |
| [1400. Construct K Palindrome Strings](https://leetcode.com/problems/construct-k-palindrome-strings/) | `O(n)` | `O(1)` | [Notes](continuation-1391-1400.md) |

## 1401-1500

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1401. Circle and Rectangle Overlapping](https://leetcode.com/problems/circle-and-rectangle-overlapping/) | `O(1)` | `O(1)` | [Notes](continuation-1401-1410.md) |
| [1402. Reducing Dishes](https://leetcode.com/problems/reducing-dishes/) | `O(n log n)` | `O(n)` | [Notes](continuation-1401-1410.md) |
| [1403. Minimum Subsequence in Non-Increasing Order](https://leetcode.com/problems/minimum-subsequence-in-non-increasing-order/) | `O(n log n)` | `O(n)` | [Notes](continuation-1401-1410.md) |
| [1404. Number of Steps to Reduce a Number in Binary Representation to One](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-in-binary-representation-to-one/) | `O(n)` | `O(1)` | [Notes](continuation-1401-1410.md) |
| [1405. Longest Happy String](https://leetcode.com/problems/longest-happy-string/) | `O(a+b+c)` | `O(a+b+c) including output` | [Notes](continuation-1401-1410.md) |
| [1406. Stone Game III](https://leetcode.com/problems/stone-game-iii/) | `O(n)` | `O(n)` | [Notes](continuation-1401-1410.md) |
| [1408. String Matching in an Array](https://leetcode.com/problems/string-matching-in-an-array/) | `O(n²L²) worst-case matching bound` | `O(1) excluding output` | [Notes](continuation-1401-1410.md) |
| [1409. Queries on a Permutation With Key](https://leetcode.com/problems/queries-on-a-permutation-with-key/) | `O(mq)` | `O(m) excluding output` | [Notes](continuation-1401-1410.md) |
| [1410. HTML Entity Parser](https://leetcode.com/problems/html-entity-parser/) | `O(n)` | `O(n) including output` | [Notes](continuation-1401-1410.md) |
| [1411. Number of Ways to Paint N x 3 Grid](https://leetcode.com/problems/number-of-ways-to-paint-n-3-grid/) | `O(n)` | `O(1)` | [Notes](continuation-1411-1420.md) |
| [1413. Minimum Value to Get Positive Step by Step Sum](https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1411-1420.md) |
| [1414. Find the Minimum Number of Fibonacci Numbers Whose Sum Is K](https://leetcode.com/problems/find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k/) | `O(log k)` | `O(log k)` | [Notes](continuation-1411-1420.md) |
| [1415. The k-th Lexicographical String of All Happy Strings of Length n](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/) | `O(n)` | `O(n) including output` | [Notes](continuation-1411-1420.md) |
| [1416. Restore The Array](https://leetcode.com/problems/restore-the-array/) | `O(n log k)` | `O(n)` | [Notes](continuation-1411-1420.md) |
| [1417. Reformat The String](https://leetcode.com/problems/reformat-the-string/) | `O(n)` | `O(n)` | [Notes](continuation-1411-1420.md) |
| [1418. Display Table of Food Orders in a Restaurant](https://leetcode.com/problems/display-table-of-food-orders-in-a-restaurant/) | `O(n + f log f + t log t + tf)` | `O(n) excluding output` | [Notes](continuation-1411-1420.md) |
| [1419. Minimum Number of Frogs Croaking](https://leetcode.com/problems/minimum-number-of-frogs-croaking/) | `O(n)` | `O(1)` | [Notes](continuation-1411-1420.md) |
| [1420. Build Array Where You Can Find The Maximum Exactly K Comparisons](https://leetcode.com/problems/build-array-where-you-can-find-the-maximum-exactly-k-comparisons/) | `O(nmk)` | `O(mk)` | [Notes](continuation-1411-1420.md) |
| [1422. Maximum Score After Splitting a String](https://leetcode.com/problems/maximum-score-after-splitting-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-1421-1430.md) |
| [1423. Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/) | `O(n)` | `O(1)` | [Notes](continuation-1421-1430.md) |
| [1424. Diagonal Traverse II](https://leetcode.com/problems/diagonal-traverse-ii/) | `O(n)` | `O(n)` | [Notes](continuation-1421-1430.md) |
| [1425. Constrained Subsequence Sum](https://leetcode.com/problems/constrained-subsequence-sum/) | `O(n)` | `O(k)` | [Notes](continuation-1421-1430.md) |
| [1431. Kids With the Greatest Number of Candies](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1431-1440.md) |
| [1432. Max Difference You Can Get From Changing an Integer](https://leetcode.com/problems/max-difference-you-can-get-from-changing-an-integer/) | `O(d)` | `O(d)` | [Notes](continuation-1431-1440.md) |
| [1433. Check If a String Can Break Another String](https://leetcode.com/problems/check-if-a-string-can-break-another-string/) | `O(n log n)` | `O(n)` | [Notes](continuation-1431-1440.md) |
| [1434. Number of Ways to Wear Different Hats to Each Other](https://leetcode.com/problems/number-of-ways-to-wear-different-hats-to-each-other/) | `O(40 n 2^n)` | `O(2^n + 40n)` | [Notes](continuation-1431-1440.md) |
| [1436. Destination City](https://leetcode.com/problems/destination-city/) | `O(n)` | `O(n)` | [Notes](continuation-1431-1440.md) |
| [1437. Check If All 1's Are at Least Length K Places Away](https://leetcode.com/problems/check-if-all-1s-are-at-least-length-k-places-away/) | `O(n)` | `O(1)` | [Notes](continuation-1431-1440.md) |
| [1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | `O(n)` | `O(n)` | [Notes](continuation-1431-1440.md) |
| [1439. Find the Kth Smallest Sum of a Matrix With Sorted Rows](https://leetcode.com/problems/find-the-kth-smallest-sum-of-a-matrix-with-sorted-rows/) | `O(m k log(k+1))` | `O(k)` | [Notes](continuation-1431-1440.md) |
| [1441. Build an Array With Stack Operations](https://leetcode.com/problems/build-an-array-with-stack-operations/) | `O(last target)` | `O(1) excluding output` | [Notes](continuation-1441-1450.md) |
| [1442. Count Triplets That Can Form Two Arrays of Equal XOR](https://leetcode.com/problems/count-triplets-that-can-form-two-arrays-of-equal-xor/) | `O(n)` | `O(n)` | [Notes](continuation-1441-1450.md) |
| [1443. Minimum Time to Collect All Apples in a Tree](https://leetcode.com/problems/minimum-time-to-collect-all-apples-in-a-tree/) | `O(n)` | `O(n)` | [Notes](continuation-1441-1450.md) |
| [1444. Number of Ways of Cutting a Pizza](https://leetcode.com/problems/number-of-ways-of-cutting-a-pizza/) | `O(kmn(m+n))` | `O(kmn)` | [Notes](continuation-1441-1450.md) |
| [1446. Consecutive Characters](https://leetcode.com/problems/consecutive-characters/) | `O(n)` | `O(1)` | [Notes](continuation-1441-1450.md) |
| [1447. Simplified Fractions](https://leetcode.com/problems/simplified-fractions/) | `O(n² log n)` | `O(1) excluding output` | [Notes](continuation-1441-1450.md) |
| [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-1441-1450.md) |
| [1449. Form Largest Integer With Digits That Add up to Target](https://leetcode.com/problems/form-largest-integer-with-digits-that-add-up-to-target/) | `O(target)` | `O(target)` | [Notes](continuation-1441-1450.md) |
| [1450. Number of Students Doing Homework at a Given Time](https://leetcode.com/problems/number-of-students-doing-homework-at-a-given-time/) | `O(n)` | `O(1)` | [Notes](continuation-1441-1450.md) |
| [1451. Rearrange Words in a Sentence](https://leetcode.com/problems/rearrange-words-in-a-sentence/) | `O(n + w log w)` | `O(n)` | [Notes](continuation-1451-1460.md) |
| [1452. People Whose List of Favorite Companies Is Not a Subset of Another List](https://leetcode.com/problems/people-whose-list-of-favorite-companies-is-not-a-subset-of-another-list/) | `O(n²m)` | `O(nm)` | [Notes](continuation-1451-1460.md) |
| [1453. Maximum Number of Darts Inside of a Circular Dartboard](https://leetcode.com/problems/maximum-number-of-darts-inside-of-a-circular-dartboard/) | `O(n³)` | `O(1)` | [Notes](continuation-1451-1460.md) |
| [1455. Check If a Word Occurs As a Prefix of Any Word in a Sentence](https://leetcode.com/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/) | `O(n)` | `O(n)` | [Notes](continuation-1451-1460.md) |
| [1456. Maximum Number of Vowels in a Substring of Given Length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | `O(n)` | `O(1)` | [Notes](continuation-1451-1460.md) |
| [1457. Pseudo-Palindromic Paths in a Binary Tree](https://leetcode.com/problems/pseudo-palindromic-paths-in-a-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-1451-1460.md) |
| [1458. Max Dot Product of Two Subsequences](https://leetcode.com/problems/max-dot-product-of-two-subsequences/) | `O(nm)` | `O(m)` | [Notes](continuation-1451-1460.md) |
| [1460. Make Two Arrays Equal by Reversing Subarrays](https://leetcode.com/problems/make-two-arrays-equal-by-reversing-subarrays/) | `O(n)` | `O(n)` | [Notes](continuation-1451-1460.md) |
| [1461. Check If a String Contains All Binary Codes of Size K](https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/) | `O(n)` | `O(2^k)` | [Notes](continuation-1461-1470.md) |
| [1462. Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | `O(n³) worst-case bit complexity` | `O(n²) bits excluding output` | [Notes](continuation-1461-1470.md) |
| [1463. Cherry Pickup II](https://leetcode.com/problems/cherry-pickup-ii/) | `O(mn²)` | `O(n²)` | [Notes](continuation-1461-1470.md) |
| [1464. Maximum Product of Two Elements in an Array](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/) | `O(n)` | `O(1)` | [Notes](continuation-1461-1470.md) |
| [1465. Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts](https://leetcode.com/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/) | `O(h log h + v log v)` | `O(h+v)` | [Notes](continuation-1461-1470.md) |
| [1466. Reorder Routes to Make All Paths Lead to the City Zero](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/) | `O(n)` | `O(n)` | [Notes](continuation-1461-1470.md) |
| [1467. Probability of a Two Boxes Having The Same Number of Distinct Balls](https://leetcode.com/problems/probability-of-a-two-boxes-having-the-same-number-of-distinct-balls/) | `O(c²B²) upper bound` | `O(cB)` | [Notes](continuation-1461-1470.md) |
| [1470. Shuffle the Array](https://leetcode.com/problems/shuffle-the-array/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1461-1470.md) |
| [1471. The k Strongest Values in an Array](https://leetcode.com/problems/the-k-strongest-values-in-an-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-1471-1480.md) |
| [1472. Design Browser History](https://leetcode.com/problems/design-browser-history/) | `O(1) navigation, O(n) worst-case visit` | `O(n)` | [Notes](continuation-1471-1480.md) |
| [1473. Paint House III](https://leetcode.com/problems/paint-house-iii/) | `O(mt n²)` | `O(tn)` | [Notes](continuation-1471-1480.md) |
| [1475. Final Prices With a Special Discount in a Shop](https://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop/) | `O(n)` | `O(n)` | [Notes](continuation-1471-1480.md) |
| [1476. Subrectangle Queries](https://leetcode.com/problems/subrectangle-queries/) | `O(1) update, O(u) query` | `O(u)` | [Notes](continuation-1471-1480.md) |
| [1477. Find Two Non-overlapping Sub-arrays Each With Target Sum](https://leetcode.com/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/) | `O(n)` | `O(n)` | [Notes](continuation-1471-1480.md) |
| [1478. Allocate Mailboxes](https://leetcode.com/problems/allocate-mailboxes/) | `O(kn²)` | `O(n²)` | [Notes](continuation-1471-1480.md) |
| [1480. Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1471-1480.md) |
| [1481. Least Number of Unique Integers after K Removals](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/) | `O(n + d log d)` | `O(d)` | [Notes](continuation-1481-1490.md) |
| [1482. Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | `O(n log D)` | `O(1)` | [Notes](continuation-1481-1490.md) |
| [1483. Kth Ancestor of a Tree Node](https://leetcode.com/problems/kth-ancestor-of-a-tree-node/) | `O(n log n) build, O(log k) query` | `O(n log n)` | [Notes](continuation-1481-1490.md) |
| [1486. XOR Operation in an Array](https://leetcode.com/problems/xor-operation-in-an-array/) | `O(1)` | `O(1)` | [Notes](continuation-1481-1490.md) |
| [1487. Making File Names Unique](https://leetcode.com/problems/making-file-names-unique/) | `O(n) amortized dictionary work` | `O(n)` | [Notes](continuation-1481-1490.md) |
| [1488. Avoid Flood in The City](https://leetcode.com/problems/avoid-flood-in-the-city/) | `O(n log n)` | `O(n)` | [Notes](continuation-1481-1490.md) |
| [1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) | `O(E² alpha(V))` | `O(V + E)` | [Notes](continuation-1481-1490.md) |
| [1491. Average Salary Excluding the Minimum and Maximum Salary](https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/) | `O(n)` | `O(1)` | [Notes](continuation-1491-1500.md) |
| [1492. The kth Factor of n](https://leetcode.com/problems/the-kth-factor-of-n/) | `O(sqrt(n))` | `O(sqrt(n))` | [Notes](continuation-1491-1500.md) |
| [1493. Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/) | `O(n)` | `O(1)` | [Notes](continuation-1491-1500.md) |
| [1494. Parallel Courses II](https://leetcode.com/problems/parallel-courses-ii/) | `O(n 3^n) upper bound` | `O(n + 2^n)` | [Notes](continuation-1491-1500.md) |
| [1496. Path Crossing](https://leetcode.com/problems/path-crossing/) | `O(n)` | `O(n)` | [Notes](continuation-1491-1500.md) |
| [1497. Check If Array Pairs Are Divisible by k](https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/) | `O(n)` | `O(min(n,k))` | [Notes](continuation-1491-1500.md) |
| [1498. Number of Subsequences That Satisfy the Given Sum Condition](https://leetcode.com/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/) | `O(n log n)` | `O(n)` | [Notes](continuation-1491-1500.md) |
| [1499. Max Value of Equation](https://leetcode.com/problems/max-value-of-equation/) | `O(n)` | `O(n)` | [Notes](continuation-1491-1500.md) |

## 1501-1600

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1502. Can Make Arithmetic Progression From Sequence](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/) | `O(n log n)` | `O(n)` | [Notes](continuation-1501-1510.md) |
| [1503. Last Moment Before All Ants Fall Out of a Plank](https://leetcode.com/problems/last-moment-before-all-ants-fall-out-of-a-plank/) | `O(n)` | `O(1)` | [Notes](continuation-1501-1510.md) |
| [1504. Count Submatrices With All Ones](https://leetcode.com/problems/count-submatrices-with-all-ones/) | `O(mn)` | `O(n)` | [Notes](continuation-1501-1510.md) |
| [1505. Minimum Possible Integer After at Most K Adjacent Swaps On Digits](https://leetcode.com/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/) | `O(n log n)` | `O(n)` | [Notes](continuation-1501-1510.md) |
| [1507. Reformat Date](https://leetcode.com/problems/reformat-date/) | `O(1)` | `O(1)` | [Notes](continuation-1501-1510.md) |
| [1508. Range Sum of Sorted Subarray Sums](https://leetcode.com/problems/range-sum-of-sorted-subarray-sums/) | `O(n + right log n)` | `O(n)` | [Notes](continuation-1501-1510.md) |
| [1509. Minimum Difference Between Largest and Smallest Value in Three Moves](https://leetcode.com/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/) | `O(n log n)` | `O(n)` | [Notes](continuation-1501-1510.md) |
| [1510. Stone Game IV](https://leetcode.com/problems/stone-game-iv/) | `O(n sqrt(n))` | `O(n)` | [Notes](continuation-1501-1510.md) |
| [1512. Number of Good Pairs](https://leetcode.com/problems/number-of-good-pairs/) | `O(n)` | `O(n)` | [Notes](continuation-1511-1520.md) |
| [1513. Number of Substrings With Only 1s](https://leetcode.com/problems/number-of-substrings-with-only-1s/) | `O(n)` | `O(1)` | [Notes](continuation-1511-1520.md) |
| [1514. Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | `O((V+E) log V)` | `O(V+E)` | [Notes](continuation-1511-1520.md) |
| [1515. Best Position for a Service Centre](https://leetcode.com/problems/best-position-for-a-service-centre/) | `O(n log²(R/epsilon))` | `O(1)` | [Notes](continuation-1511-1520.md) |
| [1518. Water Bottles](https://leetcode.com/problems/water-bottles/) | `O(1)` | `O(1)` | [Notes](continuation-1511-1520.md) |
| [1519. Number of Nodes in the Sub-Tree With the Same Label](https://leetcode.com/problems/number-of-nodes-in-the-sub-tree-with-the-same-label/) | `O(n)` | `O(n)` | [Notes](continuation-1511-1520.md) |
| [1520. Maximum Number of Non-Overlapping Substrings](https://leetcode.com/problems/maximum-number-of-non-overlapping-substrings/) | `O(26n)` | `O(26) excluding output` | [Notes](continuation-1511-1520.md) |
| [1521. Find a Value of a Mysterious Function Closest to Target](https://leetcode.com/problems/find-a-value-of-a-mysterious-function-closest-to-target/) | `O(n log M)` | `O(log M)` | [Notes](continuation-1521-1530.md) |
| [1523. Count Odd Numbers in an Interval Range](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/) | `O(1)` | `O(1)` | [Notes](continuation-1521-1530.md) |
| [1524. Number of Sub-arrays With Odd Sum](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1521-1530.md) |
| [1525. Number of Good Ways to Split a String](https://leetcode.com/problems/number-of-good-ways-to-split-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-1521-1530.md) |
| [1526. Minimum Number of Increments on Subarrays to Form a Target Array](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/) | `O(n)` | `O(1)` | [Notes](continuation-1521-1530.md) |
| [1528. Shuffle String](https://leetcode.com/problems/shuffle-string/) | `O(n)` | `O(n)` | [Notes](continuation-1521-1530.md) |
| [1529. Minimum Suffix Flips](https://leetcode.com/problems/minimum-suffix-flips/) | `O(n)` | `O(1)` | [Notes](continuation-1521-1530.md) |
| [1530. Number of Good Leaf Nodes Pairs](https://leetcode.com/problems/number-of-good-leaf-nodes-pairs/) | `O(n d²)` | `O(n d)` | [Notes](continuation-1521-1530.md) |
| [1531. String Compression II](https://leetcode.com/problems/string-compression-ii/) | `O(n²k)` | `O(nk)` | [Notes](continuation-1531-1540.md) |
| [1534. Count Good Triplets](https://leetcode.com/problems/count-good-triplets/) | `O(n³)` | `O(1)` | [Notes](continuation-1531-1540.md) |
| [1535. Find the Winner of an Array Game](https://leetcode.com/problems/find-the-winner-of-an-array-game/) | `O(n)` | `O(1)` | [Notes](continuation-1531-1540.md) |
| [1536. Minimum Swaps to Arrange a Binary Grid](https://leetcode.com/problems/minimum-swaps-to-arrange-a-binary-grid/) | `O(n²)` | `O(n)` | [Notes](continuation-1531-1540.md) |
| [1537. Get the Maximum Score](https://leetcode.com/problems/get-the-maximum-score/) | `O(n+m)` | `O(1)` | [Notes](continuation-1531-1540.md) |
| [1539. Kth Missing Positive Number](https://leetcode.com/problems/kth-missing-positive-number/) | `O(log n)` | `O(1)` | [Notes](continuation-1531-1540.md) |
| [1540. Can Convert String in K Moves](https://leetcode.com/problems/can-convert-string-in-k-moves/) | `O(n)` | `O(1)` | [Notes](continuation-1531-1540.md) |
| [1541. Minimum Insertions to Balance a Parentheses String](https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/) | `O(n)` | `O(1)` | [Notes](continuation-1541-1550.md) |
| [1542. Find Longest Awesome Substring](https://leetcode.com/problems/find-longest-awesome-substring/) | `O(10n)` | `O(2^10)` | [Notes](continuation-1541-1550.md) |
| [1544. Make The String Great](https://leetcode.com/problems/make-the-string-great/) | `O(n)` | `O(n)` | [Notes](continuation-1541-1550.md) |
| [1545. Find Kth Bit in Nth Binary String](https://leetcode.com/problems/find-kth-bit-in-nth-binary-string/) | `O(n)` | `O(1)` | [Notes](continuation-1541-1550.md) |
| [1546. Maximum Number of Non-Overlapping Subarrays With Sum Equals Target](https://leetcode.com/problems/maximum-number-of-non-overlapping-subarrays-with-sum-equals-target/) | `O(n)` | `O(n)` | [Notes](continuation-1541-1550.md) |
| [1547. Minimum Cost to Cut a Stick](https://leetcode.com/problems/minimum-cost-to-cut-a-stick/) | `O(c³)` | `O(c²)` | [Notes](continuation-1541-1550.md) |
| [1550. Three Consecutive Odds](https://leetcode.com/problems/three-consecutive-odds/) | `O(n)` | `O(1)` | [Notes](continuation-1541-1550.md) |
| [1551. Minimum Operations to Make Array Equal](https://leetcode.com/problems/minimum-operations-to-make-array-equal/) | `O(1)` | `O(1)` | [Notes](continuation-1551-1560.md) |
| [1552. Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/) | `O(n log n + n log D)` | `O(n)` | [Notes](continuation-1551-1560.md) |
| [1553. Minimum Number of Days to Eat N Oranges](https://leetcode.com/problems/minimum-number-of-days-to-eat-n-oranges/) | `O(log² n)` | `O(log² n)` | [Notes](continuation-1551-1560.md) |
| [1556. Thousand Separator](https://leetcode.com/problems/thousand-separator/) | `O(d)` | `O(d)` | [Notes](continuation-1551-1560.md) |
| [1557. Minimum Number of Vertices to Reach All Nodes](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes/) | `O(V+E)` | `O(V)` | [Notes](continuation-1551-1560.md) |
| [1558. Minimum Numbers of Function Calls to Make Target Array](https://leetcode.com/problems/minimum-numbers-of-function-calls-to-make-target-array/) | `O(n)` | `O(1)` | [Notes](continuation-1551-1560.md) |
| [1559. Detect Cycles in 2D Grid](https://leetcode.com/problems/detect-cycles-in-2d-grid/) | `O(mn)` | `O(mn)` | [Notes](continuation-1551-1560.md) |
| [1560. Most Visited Sector in a Circular Track](https://leetcode.com/problems/most-visited-sector-in-a-circular-track/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1551-1560.md) |
| [1561. Maximum Number of Coins You Can Get](https://leetcode.com/problems/maximum-number-of-coins-you-can-get/) | `O(n log n)` | `O(n)` | [Notes](continuation-1561-1570.md) |
| [1562. Find Latest Group of Size M](https://leetcode.com/problems/find-latest-group-of-size-m/) | `O(n)` | `O(n)` | [Notes](continuation-1561-1570.md) |
| [1563. Stone Game V](https://leetcode.com/problems/stone-game-v/) | `O(n² log n)` | `O(n²)` | [Notes](continuation-1561-1570.md) |
| [1566. Detect Pattern of Length M Repeated K or More Times](https://leetcode.com/problems/detect-pattern-of-length-m-repeated-k-or-more-times/) | `O(n)` | `O(1)` | [Notes](continuation-1561-1570.md) |
| [1567. Maximum Length of Subarray With Positive Product](https://leetcode.com/problems/maximum-length-of-subarray-with-positive-product/) | `O(n)` | `O(1)` | [Notes](continuation-1561-1570.md) |
| [1568. Minimum Number of Days to Disconnect Island](https://leetcode.com/problems/minimum-number-of-days-to-disconnect-island/) | `O((mn)²)` | `O(mn)` | [Notes](continuation-1561-1570.md) |
| [1569. Number of Ways to Reorder Array to Get Same BST](https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/) | `O(n) tree construction plus binomial evaluation` | `O(n)` | [Notes](continuation-1561-1570.md) |
| [1572. Matrix Diagonal Sum](https://leetcode.com/problems/matrix-diagonal-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1571-1580.md) |
| [1573. Number of Ways to Split a String](https://leetcode.com/problems/number-of-ways-to-split-a-string/) | `O(n)` | `O(n)` | [Notes](continuation-1571-1580.md) |
| [1574. Shortest Subarray to be Removed to Make Array Sorted](https://leetcode.com/problems/shortest-subarray-to-be-removed-to-make-array-sorted/) | `O(n)` | `O(1)` | [Notes](continuation-1571-1580.md) |
| [1575. Count All Possible Routes](https://leetcode.com/problems/count-all-possible-routes/) | `O(n²f)` | `O(n²+nf)` | [Notes](continuation-1571-1580.md) |
| [1576. Replace All ?'s to Avoid Consecutive Repeating Characters](https://leetcode.com/problems/replace-all-s-to-avoid-consecutive-repeating-characters/) | `O(n)` | `O(n)` | [Notes](continuation-1571-1580.md) |
| [1577. Number of Ways Where Square of Number Is Equal to Product of Two Numbers](https://leetcode.com/problems/number-of-ways-where-square-of-number-is-equal-to-product-of-two-numbers/) | `O(de)` | `O(d+e)` | [Notes](continuation-1571-1580.md) |
| [1578. Minimum Time to Make Rope Colorful](https://leetcode.com/problems/minimum-time-to-make-rope-colorful/) | `O(n)` | `O(1)` | [Notes](continuation-1571-1580.md) |
| [1579. Remove Max Number of Edges to Keep Graph Fully Traversable](https://leetcode.com/problems/remove-max-number-of-edges-to-keep-graph-fully-traversable/) | `O((E+V) log V)` | `O(V)` | [Notes](continuation-1571-1580.md) |
| [1582. Special Positions in a Binary Matrix](https://leetcode.com/problems/special-positions-in-a-binary-matrix/) | `O(mn)` | `O(m+n)` | [Notes](continuation-1581-1590.md) |
| [1583. Count Unhappy Friends](https://leetcode.com/problems/count-unhappy-friends/) | `O(n²)` | `O(n²)` | [Notes](continuation-1581-1590.md) |
| [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | `O(n²)` | `O(n)` | [Notes](continuation-1581-1590.md) |
| [1585. Check If String Is Transformable With Substring Sort Operations](https://leetcode.com/problems/check-if-string-is-transformable-with-substring-sort-operations/) | `O(10n)` | `O(n)` | [Notes](continuation-1581-1590.md) |
| [1588. Sum of All Odd Length Subarrays](https://leetcode.com/problems/sum-of-all-odd-length-subarrays/) | `O(n)` | `O(1)` | [Notes](continuation-1581-1590.md) |
| [1589. Maximum Sum Obtained of Any Permutation](https://leetcode.com/problems/maximum-sum-obtained-of-any-permutation/) | `O(n log n + q)` | `O(n)` | [Notes](continuation-1581-1590.md) |
| [1590. Make Sum Divisible by P](https://leetcode.com/problems/make-sum-divisible-by-p/) | `O(n)` | `O(n)` | [Notes](continuation-1581-1590.md) |
| [1591. Strange Printer II](https://leetcode.com/problems/strange-printer-ii/) | `O(cmn)` | `O(c²)` | [Notes](continuation-1591-1600.md) |
| [1592. Rearrange Spaces Between Words](https://leetcode.com/problems/rearrange-spaces-between-words/) | `O(n)` | `O(n)` | [Notes](continuation-1591-1600.md) |
| [1593. Split a String Into the Max Number of Unique Substrings](https://leetcode.com/problems/split-a-string-into-the-max-number-of-unique-substrings/) | `O(n² 2^n) upper bound` | `O(n)` | [Notes](continuation-1591-1600.md) |
| [1594. Maximum Non Negative Product in a Matrix](https://leetcode.com/problems/maximum-non-negative-product-in-a-matrix/) | `O(mn)` | `O(mn)` | [Notes](continuation-1591-1600.md) |
| [1595. Minimum Cost to Connect Two Groups of Points](https://leetcode.com/problems/minimum-cost-to-connect-two-groups-of-points/) | `O(m n 2^n)` | `O(2^n)` | [Notes](continuation-1591-1600.md) |
| [1598. Crawler Log Folder](https://leetcode.com/problems/crawler-log-folder/) | `O(n)` | `O(1)` | [Notes](continuation-1591-1600.md) |
| [1599. Maximum Profit of Operating a Centennial Wheel](https://leetcode.com/problems/maximum-profit-of-operating-a-centennial-wheel/) | `O(n + total customers)` | `O(1)` | [Notes](continuation-1591-1600.md) |
| [1600. Throne Inheritance](https://leetcode.com/problems/throne-inheritance/) | `O(1) update, O(n) query` | `O(n)` | [Notes](continuation-1591-1600.md) |

## 1601-1700

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1601. Maximum Number of Achievable Transfer Requests](https://leetcode.com/problems/maximum-number-of-achievable-transfer-requests/) | `O((n+m)2^m)` | `O(n+m)` | [Notes](continuation-1601-1610.md) |
| [1603. Design Parking System](https://leetcode.com/problems/design-parking-system/) | `O(1)` | `O(1)` | [Notes](continuation-1601-1610.md) |
| [1604. Alert Using Same Key-Card Three or More Times in a One Hour Period](https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/) | `O(n log n)` | `O(n)` | [Notes](continuation-1601-1610.md) |
| [1605. Find Valid Matrix Given Row and Column Sums](https://leetcode.com/problems/find-valid-matrix-given-row-and-column-sums/) | `O(mn)` | `O(m+n) excluding output` | [Notes](continuation-1601-1610.md) |
| [1606. Find Servers That Handled Most Number of Requests](https://leetcode.com/problems/find-servers-that-handled-most-number-of-requests/) | `O(k+n log(k+1))` | `O(k)` | [Notes](continuation-1601-1610.md) |
| [1608. Special Array With X Elements Greater Than or Equal X](https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x/) | `O(n log n)` | `O(n)` | [Notes](continuation-1601-1610.md) |
| [1609. Even Odd Tree](https://leetcode.com/problems/even-odd-tree/) | `O(n)` | `O(w)` | [Notes](continuation-1601-1610.md) |
| [1610. Maximum Number of Visible Points](https://leetcode.com/problems/maximum-number-of-visible-points/) | `O(n log n)` | `O(n)` | [Notes](continuation-1601-1610.md) |
| [1611. Minimum One Bit Operations to Make Integers Zero](https://leetcode.com/problems/minimum-one-bit-operations-to-make-integers-zero/) | `O(log n)` | `O(1)` | [Notes](continuation-1611-1620.md) |
| [1614. Maximum Nesting Depth of the Parentheses](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/) | `O(n)` | `O(1)` | [Notes](continuation-1611-1620.md) |
| [1615. Maximal Network Rank](https://leetcode.com/problems/maximal-network-rank/) | `O(n²+E)` | `O(n+E)` | [Notes](continuation-1611-1620.md) |
| [1616. Split Two Strings to Make Palindrome](https://leetcode.com/problems/split-two-strings-to-make-palindrome/) | `O(n)` | `O(1)` | [Notes](continuation-1611-1620.md) |
| [1617. Count Subtrees With Max Distance Between Cities](https://leetcode.com/problems/count-subtrees-with-max-distance-between-cities/) | `O(n 2^n)` | `O(n)` | [Notes](continuation-1611-1620.md) |
| [1619. Mean of Array After Removing Some Elements](https://leetcode.com/problems/mean-of-array-after-removing-some-elements/) | `O(n log n)` | `O(n)` | [Notes](continuation-1611-1620.md) |
| [1620. Coordinate With Maximum Network Quality](https://leetcode.com/problems/coordinate-with-maximum-network-quality/) | `O(XYn)` | `O(1)` | [Notes](continuation-1611-1620.md) |
| [1621. Number of Sets of K Non-Overlapping Line Segments](https://leetcode.com/problems/number-of-sets-of-k-non-overlapping-line-segments/) | `Binomial evaluation` | `O(n+k) bits for the coefficient` | [Notes](continuation-1621-1630.md) |
| [1622. Fancy Sequence](https://leetcode.com/problems/fancy-sequence/) | `O(log P) append, O(1) other operations` | `O(n)` | [Notes](continuation-1621-1630.md) |
| [1624. Largest Substring Between Two Equal Characters](https://leetcode.com/problems/largest-substring-between-two-equal-characters/) | `O(n)` | `O(1)` | [Notes](continuation-1621-1630.md) |
| [1625. Lexicographically Smallest String After Applying Operations](https://leetcode.com/problems/lexicographically-smallest-string-after-applying-operations/) | `O(n²) with at most 100 shifts per rotation` | `O(n²)` | [Notes](continuation-1621-1630.md) |
| [1626. Best Team With No Conflicts](https://leetcode.com/problems/best-team-with-no-conflicts/) | `O(n²)` | `O(n)` | [Notes](continuation-1621-1630.md) |
| [1627. Graph Connectivity With Threshold](https://leetcode.com/problems/graph-connectivity-with-threshold/) | `O((n log n + q) alpha(n))` | `O(n) excluding output` | [Notes](continuation-1621-1630.md) |
| [1629. Slowest Key](https://leetcode.com/problems/slowest-key/) | `O(n)` | `O(1)` | [Notes](continuation-1621-1630.md) |
| [1630. Arithmetic Subarrays](https://leetcode.com/problems/arithmetic-subarrays/) | `O(total query lengths)` | `O(max query length)` | [Notes](continuation-1621-1630.md) |
| [1631. Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | `O(mn log(mn))` | `O(mn)` | [Notes](continuation-1631-1640.md) |
| [1632. Rank Transform of a Matrix](https://leetcode.com/problems/rank-transform-of-a-matrix/) | `O(mn log(mn))` | `O(mn)` | [Notes](continuation-1631-1640.md) |
| [1636. Sort Array by Increasing Frequency](https://leetcode.com/problems/sort-array-by-increasing-frequency/) | `O(n log n)` | `O(n)` | [Notes](continuation-1631-1640.md) |
| [1637. Widest Vertical Area Between Two Points Containing No Points](https://leetcode.com/problems/widest-vertical-area-between-two-points-containing-no-points/) | `O(n log n)` | `O(n)` | [Notes](continuation-1631-1640.md) |
| [1638. Count Substrings That Differ by One Character](https://leetcode.com/problems/count-substrings-that-differ-by-one-character/) | `O(mn)` | `O(n)` | [Notes](continuation-1631-1640.md) |
| [1639. Number of Ways to Form a Target String Given a Dictionary](https://leetcode.com/problems/number-of-ways-to-form-a-target-string-given-a-dictionary/) | `O(wm+mt)` | `O(w+t)` | [Notes](continuation-1631-1640.md) |
| [1640. Check Array Formation Through Concatenation](https://leetcode.com/problems/check-array-formation-through-concatenation/) | `O(n)` | `O(n)` | [Notes](continuation-1631-1640.md) |
| [1641. Count Sorted Vowel Strings](https://leetcode.com/problems/count-sorted-vowel-strings/) | `O(1)` | `O(1)` | [Notes](continuation-1641-1650.md) |
| [1642. Furthest Building You Can Reach](https://leetcode.com/problems/furthest-building-you-can-reach/) | `O(n log(l+2))` | `O(l+1)` | [Notes](continuation-1641-1650.md) |
| [1643. Kth Smallest Instructions](https://leetcode.com/problems/kth-smallest-instructions/) | `O(h+v) binomial evaluations` | `O(h+v)` | [Notes](continuation-1641-1650.md) |
| [1646. Get Maximum in Generated Array](https://leetcode.com/problems/get-maximum-in-generated-array/) | `O(n)` | `O(n)` | [Notes](continuation-1641-1650.md) |
| [1647. Minimum Deletions to Make Character Frequencies Unique](https://leetcode.com/problems/minimum-deletions-to-make-character-frequencies-unique/) | `O(n)` | `O(1)` | [Notes](continuation-1641-1650.md) |
| [1648. Sell Diminishing-Valued Colored Balls](https://leetcode.com/problems/sell-diminishing-valued-colored-balls/) | `O(n log n)` | `O(n)` | [Notes](continuation-1641-1650.md) |
| [1649. Create Sorted Array through Instructions](https://leetcode.com/problems/create-sorted-array-through-instructions/) | `O(n log M)` | `O(M)` | [Notes](continuation-1641-1650.md) |
| [1652. Defuse the Bomb](https://leetcode.com/problems/defuse-the-bomb/) | `O(n+abs(k))` | `O(1) excluding output` | [Notes](continuation-1651-1660.md) |
| [1653. Minimum Deletions to Make String Balanced](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced/) | `O(n)` | `O(1)` | [Notes](continuation-1651-1660.md) |
| [1654. Minimum Jumps to Reach Home](https://leetcode.com/problems/minimum-jumps-to-reach-home/) | `O(B)` | `O(B)` | [Notes](continuation-1651-1660.md) |
| [1655. Distribute Repeating Integers](https://leetcode.com/problems/distribute-repeating-integers/) | `O(m 3^m+n)` | `O(m 2^m+n)` | [Notes](continuation-1651-1660.md) |
| [1656. Design an Ordered Stream](https://leetcode.com/problems/design-an-ordered-stream/) | `O(n) total emission` | `O(n)` | [Notes](continuation-1651-1660.md) |
| [1657. Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close/) | `O(n+m)` | `O(1)` | [Notes](continuation-1651-1660.md) |
| [1658. Minimum Operations to Reduce X to Zero](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero/) | `O(n)` | `O(1)` | [Notes](continuation-1651-1660.md) |
| [1659. Maximize Grid Happiness](https://leetcode.com/problems/maximize-grid-happiness/) | `O(mn 3^w I E)` | `O(mn 3^w I E)` | [Notes](continuation-1651-1660.md) |
| [1662. Check If Two String Arrays are Equivalent](https://leetcode.com/problems/check-if-two-string-arrays-are-equivalent/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-1661-1670.md) |
| [1663. Smallest String With A Given Numeric Value](https://leetcode.com/problems/smallest-string-with-a-given-numeric-value/) | `O(n)` | `O(n) including output` | [Notes](continuation-1661-1670.md) |
| [1664. Ways to Make a Fair Array](https://leetcode.com/problems/ways-to-make-a-fair-array/) | `O(n)` | `O(1)` | [Notes](continuation-1661-1670.md) |
| [1665. Minimum Initial Energy to Finish Tasks](https://leetcode.com/problems/minimum-initial-energy-to-finish-tasks/) | `O(n log n)` | `O(n)` | [Notes](continuation-1661-1670.md) |
| [1668. Maximum Repeating Substring](https://leetcode.com/problems/maximum-repeating-substring/) | `O(nm)` | `O(n)` | [Notes](continuation-1661-1670.md) |
| [1669. Merge In Between Linked Lists](https://leetcode.com/problems/merge-in-between-linked-lists/) | `O(n+m)` | `O(1)` | [Notes](continuation-1661-1670.md) |
| [1670. Design Front Middle Back Queue](https://leetcode.com/problems/design-front-middle-back-queue/) | `O(1) per operation` | `O(n)` | [Notes](continuation-1661-1670.md) |
| [1671. Minimum Number of Removals to Make Mountain Array](https://leetcode.com/problems/minimum-number-of-removals-to-make-mountain-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-1671-1680.md) |
| [1672. Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/) | `O(mn)` | `O(1)` | [Notes](continuation-1671-1680.md) |
| [1673. Find the Most Competitive Subsequence](https://leetcode.com/problems/find-the-most-competitive-subsequence/) | `O(n)` | `O(k)` | [Notes](continuation-1671-1680.md) |
| [1674. Minimum Moves to Make Array Complementary](https://leetcode.com/problems/minimum-moves-to-make-array-complementary/) | `O(n+L)` | `O(L)` | [Notes](continuation-1671-1680.md) |
| [1675. Minimize Deviation in Array](https://leetcode.com/problems/minimize-deviation-in-array/) | `O(n log M log n)` | `O(n)` | [Notes](continuation-1671-1680.md) |
| [1678. Goal Parser Interpretation](https://leetcode.com/problems/goal-parser-interpretation/) | `O(n)` | `O(n)` | [Notes](continuation-1671-1680.md) |
| [1679. Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | `O(n)` | `O(n)` | [Notes](continuation-1671-1680.md) |
| [1680. Concatenation of Consecutive Binary Numbers](https://leetcode.com/problems/concatenation-of-consecutive-binary-numbers/) | `O(n)` | `O(1)` | [Notes](continuation-1671-1680.md) |
| [1681. Minimum Incompatibility](https://leetcode.com/problems/minimum-incompatibility/) | `O(3^n) upper bound` | `O(2^n)` | [Notes](continuation-1681-1690.md) |
| [1684. Count the Number of Consistent Strings](https://leetcode.com/problems/count-the-number-of-consistent-strings/) | `O(total characters)` | `O(1)` | [Notes](continuation-1681-1690.md) |
| [1685. Sum of Absolute Differences in a Sorted Array](https://leetcode.com/problems/sum-of-absolute-differences-in-a-sorted-array/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-1681-1690.md) |
| [1686. Stone Game VI](https://leetcode.com/problems/stone-game-vi/) | `O(n log n)` | `O(n)` | [Notes](continuation-1681-1690.md) |
| [1687. Delivering Boxes from Storage to Ports](https://leetcode.com/problems/delivering-boxes-from-storage-to-ports/) | `O(n)` | `O(n)` | [Notes](continuation-1681-1690.md) |
| [1688. Count of Matches in Tournament](https://leetcode.com/problems/count-of-matches-in-tournament/) | `O(1)` | `O(1)` | [Notes](continuation-1681-1690.md) |
| [1689. Partitioning Into Minimum Number Of Deci-Binary Numbers](https://leetcode.com/problems/partitioning-into-minimum-number-of-deci-binary-numbers/) | `O(n)` | `O(1)` | [Notes](continuation-1681-1690.md) |
| [1690. Stone Game VII](https://leetcode.com/problems/stone-game-vii/) | `O(n²)` | `O(n)` | [Notes](continuation-1681-1690.md) |
| [1691. Maximum Height by Stacking Cuboids](https://leetcode.com/problems/maximum-height-by-stacking-cuboids/) | `O(n²)` | `O(n)` | [Notes](continuation-1691-1700.md) |
| [1694. Reformat Phone Number](https://leetcode.com/problems/reformat-phone-number/) | `O(n)` | `O(n)` | [Notes](continuation-1691-1700.md) |
| [1695. Maximum Erasure Value](https://leetcode.com/problems/maximum-erasure-value/) | `O(n)` | `O(n)` | [Notes](continuation-1691-1700.md) |
| [1696. Jump Game VI](https://leetcode.com/problems/jump-game-vi/) | `O(n)` | `O(k)` | [Notes](continuation-1691-1700.md) |
| [1697. Checking Existence of Edge Length Limited Paths](https://leetcode.com/problems/checking-existence-of-edge-length-limited-paths/) | `O(E log E + Q log Q + (E+Q) alpha(n))` | `O(n+E+Q)` | [Notes](continuation-1691-1700.md) |
| [1700. Number of Students Unable to Eat Lunch](https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/) | `O(n)` | `O(1)` | [Notes](continuation-1691-1700.md) |

## 1701-1800

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1701. Average Waiting Time](https://leetcode.com/problems/average-waiting-time/) | `O(n)` | `O(1)` | [Notes](continuation-1701-1710.md) |
| [1702. Maximum Binary String After Change](https://leetcode.com/problems/maximum-binary-string-after-change/) | `O(n)` | `O(n) output` | [Notes](continuation-1701-1710.md) |
| [1703. Minimum Adjacent Swaps for K Consecutive Ones](https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/) | `O(n)` | `O(n)` | [Notes](continuation-1701-1710.md) |
| [1704. Determine if String Halves Are Alike](https://leetcode.com/problems/determine-if-string-halves-are-alike/) | `O(n)` | `O(1)` | [Notes](continuation-1701-1710.md) |
| [1705. Maximum Number of Eaten Apples](https://leetcode.com/problems/maximum-number-of-eaten-apples/) | `O((n+T) log n)` | `O(n)` | [Notes](continuation-1701-1710.md) |
| [1706. Where Will the Ball Fall](https://leetcode.com/problems/where-will-the-ball-fall/) | `O(mn)` | `O(1) excluding output` | [Notes](continuation-1701-1710.md) |
| [1707. Maximum XOR With an Element From Array](https://leetcode.com/problems/maximum-xor-with-an-element-from-array/) | `O((n+q)B+n log n+q log q)` | `O(nB+q)` | [Notes](continuation-1701-1710.md) |
| [1710. Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | `O(n log n)` | `O(n)` | [Notes](continuation-1701-1710.md) |
| [1711. Count Good Meals](https://leetcode.com/problems/count-good-meals/) | `O(n log M)` | `O(n)` | [Notes](continuation-1711-1720.md) |
| [1712. Ways to Split Array Into Three Subarrays](https://leetcode.com/problems/ways-to-split-array-into-three-subarrays/) | `O(n)` | `O(n)` | [Notes](continuation-1711-1720.md) |
| [1713. Minimum Operations to Make a Subsequence](https://leetcode.com/problems/minimum-operations-to-make-a-subsequence/) | `O(m+n log m)` | `O(m)` | [Notes](continuation-1711-1720.md) |
| [1716. Calculate Money in Leetcode Bank](https://leetcode.com/problems/calculate-money-in-leetcode-bank/) | `O(1)` | `O(1)` | [Notes](continuation-1711-1720.md) |
| [1717. Maximum Score From Removing Substrings](https://leetcode.com/problems/maximum-score-from-removing-substrings/) | `O(n)` | `O(n)` | [Notes](continuation-1711-1720.md) |
| [1718. Construct the Lexicographically Largest Valid Sequence](https://leetcode.com/problems/construct-the-lexicographically-largest-valid-sequence/) | `O(n!)` | `O(n)` | [Notes](continuation-1711-1720.md) |
| [1719. Number Of Ways To Reconstruct A Tree](https://leetcode.com/problems/number-of-ways-to-reconstruct-a-tree/) | `O(v²)` | `O(v²)` | [Notes](continuation-1711-1720.md) |
| [1720. Decode XORed Array](https://leetcode.com/problems/decode-xored-array/) | `O(n)` | `O(1)` | [Notes](continuation-1711-1720.md) |
| [1721. Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) | `O(n)` | `O(1)` | [Notes](continuation-1721-1730.md) |
| [1722. Minimize Hamming Distance After Swap Operations](https://leetcode.com/problems/minimize-hamming-distance-after-swap-operations/) | `O(n+m alpha(n))` | `O(n)` | [Notes](continuation-1721-1730.md) |
| [1723. Find Minimum Time to Finish All Jobs](https://leetcode.com/problems/find-minimum-time-to-finish-all-jobs/) | `O(k^n log S)` | `O(n+k)` | [Notes](continuation-1721-1730.md) |
| [1725. Number Of Rectangles That Can Form The Largest Square](https://leetcode.com/problems/number-of-rectangles-that-can-form-the-largest-square/) | `O(n)` | `O(1)` | [Notes](continuation-1721-1730.md) |
| [1726. Tuple with Same Product](https://leetcode.com/problems/tuple-with-same-product/) | `O(n²)` | `O(n²)` | [Notes](continuation-1721-1730.md) |
| [1727. Largest Submatrix With Rearrangements](https://leetcode.com/problems/largest-submatrix-with-rearrangements/) | `O(m n log n)` | `O(n)` | [Notes](continuation-1721-1730.md) |
| [1728. Cat and Mouse II](https://leetcode.com/problems/cat-and-mouse-ii/) | `O(v² J)` | `O(v²)` | [Notes](continuation-1721-1730.md) |
| [1732. Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/) | `O(n)` | `O(1)` | [Notes](continuation-1731-1740.md) |
| [1733. Minimum Number of People to Teach](https://leetcode.com/problems/minimum-number-of-people-to-teach/) | `O(ml+fl+n)` | `O(ml+n)` | [Notes](continuation-1731-1740.md) |
| [1734. Decode XORed Permutation](https://leetcode.com/problems/decode-xored-permutation/) | `O(n)` | `O(1)` | [Notes](continuation-1731-1740.md) |
| [1735. Count Ways to Make Array With Product](https://leetcode.com/problems/count-ways-to-make-array-with-product/) | `O(q sqrt(k))` | `O(log k)` | [Notes](continuation-1731-1740.md) |
| [1736. Latest Time by Replacing Hidden Digits](https://leetcode.com/problems/latest-time-by-replacing-hidden-digits/) | `O(1)` | `O(1)` | [Notes](continuation-1731-1740.md) |
| [1737. Change Minimum Characters to Satisfy One of Three Conditions](https://leetcode.com/problems/change-minimum-characters-to-satisfy-one-of-three-conditions/) | `O(n+m)` | `O(1)` | [Notes](continuation-1731-1740.md) |
| [1738. Find Kth Largest XOR Coordinate Value](https://leetcode.com/problems/find-kth-largest-xor-coordinate-value/) | `O(m n log k)` | `O(n+k)` | [Notes](continuation-1731-1740.md) |
| [1739. Building Boxes](https://leetcode.com/problems/building-boxes/) | `O(n^(1/3))` | `O(1)` | [Notes](continuation-1731-1740.md) |
| [1742. Maximum Number of Balls in a Box](https://leetcode.com/problems/maximum-number-of-balls-in-a-box/) | `O(n log H)` | `O(log H)` | [Notes](continuation-1741-1750.md) |
| [1743. Restore the Array From Adjacent Pairs](https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/) | `O(n)` | `O(n)` | [Notes](continuation-1741-1750.md) |
| [1744. Can You Eat Your Favorite Candy on Your Favorite Day?](https://leetcode.com/problems/can-you-eat-your-favorite-candy-on-your-favorite-day/) | `O(n+q)` | `O(n)` | [Notes](continuation-1741-1750.md) |
| [1745. Palindrome Partitioning IV](https://leetcode.com/problems/palindrome-partitioning-iv/) | `O(n²)` | `O(n²)` | [Notes](continuation-1741-1750.md) |
| [1748. Sum of Unique Elements](https://leetcode.com/problems/sum-of-unique-elements/) | `O(n)` | `O(n)` | [Notes](continuation-1741-1750.md) |
| [1749. Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/) | `O(n)` | `O(1)` | [Notes](continuation-1741-1750.md) |
| [1750. Minimum Length of String After Deleting Similar Ends](https://leetcode.com/problems/minimum-length-of-string-after-deleting-similar-ends/) | `O(n)` | `O(1)` | [Notes](continuation-1741-1750.md) |
| [1751. Maximum Number of Events That Can Be Attended II](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended-ii/) | `O(n log n + nk)` | `O(n)` | [Notes](continuation-1751-1760.md) |
| [1752. Check if Array Is Sorted and Rotated](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/) | `O(n)` | `O(1)` | [Notes](continuation-1751-1760.md) |
| [1753. Maximum Score From Removing Stones](https://leetcode.com/problems/maximum-score-from-removing-stones/) | `O(1)` | `O(1)` | [Notes](continuation-1751-1760.md) |
| [1754. Largest Merge Of Two Strings](https://leetcode.com/problems/largest-merge-of-two-strings/) | `O((m+n)²)` | `O(m+n)` | [Notes](continuation-1751-1760.md) |
| [1755. Closest Subsequence Sum](https://leetcode.com/problems/closest-subsequence-sum/) | `O(n 2^(n/2))` | `O(2^(n/2))` | [Notes](continuation-1751-1760.md) |
| [1758. Minimum Changes To Make Alternating Binary String](https://leetcode.com/problems/minimum-changes-to-make-alternating-binary-string/) | `O(n)` | `O(1)` | [Notes](continuation-1751-1760.md) |
| [1759. Count Number of Homogenous Substrings](https://leetcode.com/problems/count-number-of-homogenous-substrings/) | `O(n)` | `O(1)` | [Notes](continuation-1751-1760.md) |
| [1760. Minimum Limit of Balls in a Bag](https://leetcode.com/problems/minimum-limit-of-balls-in-a-bag/) | `O(n log M)` | `O(1)` | [Notes](continuation-1751-1760.md) |
| [1761. Minimum Degree of a Connected Trio in a Graph](https://leetcode.com/problems/minimum-degree-of-a-connected-trio-in-a-graph/) | `O(n m)` | `O(n+m)` | [Notes](continuation-1761-1770.md) |
| [1763. Longest Nice Substring](https://leetcode.com/problems/longest-nice-substring/) | `O(n²)` | `O(n²)` | [Notes](continuation-1761-1770.md) |
| [1764. Form Array by Concatenating Subarrays of Another Array](https://leetcode.com/problems/form-array-by-concatenating-subarrays-of-another-array/) | `O(n+g)` | `O(max group length)` | [Notes](continuation-1761-1770.md) |
| [1765. Map of Highest Peak](https://leetcode.com/problems/map-of-highest-peak/) | `O(mn)` | `O(mn)` | [Notes](continuation-1761-1770.md) |
| [1766. Tree of Coprimes](https://leetcode.com/problems/tree-of-coprimes/) | `O(50n)` | `O(n)` | [Notes](continuation-1761-1770.md) |
| [1768. Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | `O(m+n)` | `O(m+n)` | [Notes](continuation-1761-1770.md) |
| [1769. Minimum Number of Operations to Move All Balls to Each Box](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/) | `O(n)` | `O(1)` | [Notes](continuation-1761-1770.md) |
| [1770. Maximum Score from Performing Multiplication Operations](https://leetcode.com/problems/maximum-score-from-performing-multiplication-operations/) | `O(m²)` | `O(m)` | [Notes](continuation-1761-1770.md) |
| [1771. Maximize Palindrome Length From Subsequences](https://leetcode.com/problems/maximize-palindrome-length-from-subsequences/) | `O((m+n)²)` | `O(m+n)` | [Notes](continuation-1771-1780.md) |
| [1773. Count Items Matching a Rule](https://leetcode.com/problems/count-items-matching-a-rule/) | `O(n)` | `O(1)` | [Notes](continuation-1771-1780.md) |
| [1774. Closest Dessert Cost](https://leetcode.com/problems/closest-dessert-cost/) | `O(b 3^t)` | `O(3^t)` | [Notes](continuation-1771-1780.md) |
| [1775. Equal Sum Arrays With Minimum Number of Operations](https://leetcode.com/problems/equal-sum-arrays-with-minimum-number-of-operations/) | `O(m+n)` | `O(1)` | [Notes](continuation-1771-1780.md) |
| [1776. Car Fleet II](https://leetcode.com/problems/car-fleet-ii/) | `O(n)` | `O(n)` | [Notes](continuation-1771-1780.md) |
| [1779. Find Nearest Point That Has the Same X or Y Coordinate](https://leetcode.com/problems/find-nearest-point-that-has-the-same-x-or-y-coordinate/) | `O(n)` | `O(1)` | [Notes](continuation-1771-1780.md) |
| [1780. Check if Number is a Sum of Powers of Three](https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three/) | `O(log n)` | `O(1)` | [Notes](continuation-1771-1780.md) |
| [1781. Sum of Beauty of All Substrings](https://leetcode.com/problems/sum-of-beauty-of-all-substrings/) | `O(26n²)` | `O(26)` | [Notes](continuation-1781-1790.md) |
| [1782. Count Pairs Of Nodes](https://leetcode.com/problems/count-pairs-of-nodes/) | `O(n log n + q(n+m))` | `O(n+m)` | [Notes](continuation-1781-1790.md) |
| [1784. Check if Binary String Has at Most One Segment of Ones](https://leetcode.com/problems/check-if-binary-string-has-at-most-one-segment-of-ones/) | `O(n)` | `O(1)` | [Notes](continuation-1781-1790.md) |
| [1785. Minimum Elements to Add to Form a Given Sum](https://leetcode.com/problems/minimum-elements-to-add-to-form-a-given-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1781-1790.md) |
| [1786. Number of Restricted Paths From First to Last Node](https://leetcode.com/problems/number-of-restricted-paths-from-first-to-last-node/) | `O((n+m) log n)` | `O(n+m)` | [Notes](continuation-1781-1790.md) |
| [1787. Make the XOR of All Segments Equal to Zero](https://leetcode.com/problems/make-the-xor-of-all-segments-equal-to-zero/) | `O(1024(n+k))` | `O(1024+k)` | [Notes](continuation-1781-1790.md) |
| [1790. Check if One String Swap Can Make Strings Equal](https://leetcode.com/problems/check-if-one-string-swap-can-make-strings-equal/) | `O(n)` | `O(1)` | [Notes](continuation-1781-1790.md) |
| [1791. Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | `O(1)` | `O(1)` | [Notes](continuation-1791-1800.md) |
| [1792. Maximum Average Pass Ratio](https://leetcode.com/problems/maximum-average-pass-ratio/) | `O(n + e log n)` | `O(n)` | [Notes](continuation-1791-1800.md) |
| [1793. Maximum Score of a Good Subarray](https://leetcode.com/problems/maximum-score-of-a-good-subarray/) | `O(n)` | `O(1)` | [Notes](continuation-1791-1800.md) |
| [1796. Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-1791-1800.md) |
| [1797. Design Authentication Manager](https://leetcode.com/problems/design-authentication-manager/) | `O(1) amortized per operation` | `O(n)` | [Notes](continuation-1791-1800.md) |
| [1798. Maximum Number of Consecutive Values You Can Make](https://leetcode.com/problems/maximum-number-of-consecutive-values-you-can-make/) | `O(n log n)` | `O(n)` | [Notes](continuation-1791-1800.md) |
| [1799. Maximize Score After N Operations](https://leetcode.com/problems/maximize-score-after-n-operations/) | `O(n² 2^(2n))` | `O(2^(2n))` | [Notes](continuation-1791-1800.md) |
| [1800. Maximum Ascending Subarray Sum](https://leetcode.com/problems/maximum-ascending-subarray-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1791-1800.md) |

## 1801-1900

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1801. Number of Orders in the Backlog](https://leetcode.com/problems/number-of-orders-in-the-backlog/) | `O(n log n)` | `O(n)` | [Notes](continuation-1801-1810.md) |
| [1802. Maximum Value at a Given Index in a Bounded Array](https://leetcode.com/problems/maximum-value-at-a-given-index-in-a-bounded-array/) | `O(log maxSum)` | `O(1)` | [Notes](continuation-1801-1810.md) |
| [1803. Count Pairs With XOR in a Range](https://leetcode.com/problems/count-pairs-with-xor-in-a-range/) | `O(n log M)` | `O(n log M)` | [Notes](continuation-1801-1810.md) |
| [1805. Number of Different Integers in a String](https://leetcode.com/problems/number-of-different-integers-in-a-string/) | `O(n)` | `O(n)` | [Notes](continuation-1801-1810.md) |
| [1806. Minimum Number of Operations to Reinitialize a Permutation](https://leetcode.com/problems/minimum-number-of-operations-to-reinitialize-a-permutation/) | `O(n)` | `O(1)` | [Notes](continuation-1801-1810.md) |
| [1807. Evaluate the Bracket Pairs of a String](https://leetcode.com/problems/evaluate-the-bracket-pairs-of-a-string/) | `O(n+k)` | `O(n+k)` | [Notes](continuation-1801-1810.md) |
| [1808. Maximize Number of Nice Divisors](https://leetcode.com/problems/maximize-number-of-nice-divisors/) | `O(log n)` | `O(1)` | [Notes](continuation-1801-1810.md) |
| [1812. Determine Color of a Chessboard Square](https://leetcode.com/problems/determine-color-of-a-chessboard-square/) | `O(1)` | `O(1)` | [Notes](continuation-1811-1820.md) |
| [1813. Sentence Similarity III](https://leetcode.com/problems/sentence-similarity-iii/) | `O(m+n)` | `O(m+n)` | [Notes](continuation-1811-1820.md) |
| [1814. Count Nice Pairs in an Array](https://leetcode.com/problems/count-nice-pairs-in-an-array/) | `O(n log M)` | `O(n)` | [Notes](continuation-1811-1820.md) |
| [1815. Maximum Number of Groups Getting Fresh Donuts](https://leetcode.com/problems/maximum-number-of-groups-getting-fresh-donuts/) | `O(b² product(c_i+1))` | `O(b product(c_i+1))` | [Notes](continuation-1811-1820.md) |
| [1816. Truncate Sentence](https://leetcode.com/problems/truncate-sentence/) | `O(n)` | `O(n)` | [Notes](continuation-1811-1820.md) |
| [1817. Finding the Users Active Minutes](https://leetcode.com/problems/finding-the-users-active-minutes/) | `O(n+k)` | `O(n+k)` | [Notes](continuation-1811-1820.md) |
| [1818. Minimum Absolute Sum Difference](https://leetcode.com/problems/minimum-absolute-sum-difference/) | `O(n log n)` | `O(n)` | [Notes](continuation-1811-1820.md) |
| [1819. Number of Different Subsequences GCDs](https://leetcode.com/problems/number-of-different-subsequences-gcds/) | `O(M log M)` | `O(M)` | [Notes](continuation-1811-1820.md) |
| [1822. Sign of the Product of an Array](https://leetcode.com/problems/sign-of-the-product-of-an-array/) | `O(n)` | `O(1)` | [Notes](continuation-1821-1830.md) |
| [1823. Find the Winner of the Circular Game](https://leetcode.com/problems/find-the-winner-of-the-circular-game/) | `O(n)` | `O(1)` | [Notes](continuation-1821-1830.md) |
| [1824. Minimum Sideway Jumps](https://leetcode.com/problems/minimum-sideway-jumps/) | `O(n)` | `O(n) for the input slice` | [Notes](continuation-1821-1830.md) |
| [1825. Finding MK Average](https://leetcode.com/problems/finding-mk-average/) | `O(log M) each operation` | `O(m+M)` | [Notes](continuation-1821-1830.md) |
| [1827. Minimum Operations to Make the Array Increasing](https://leetcode.com/problems/minimum-operations-to-make-the-array-increasing/) | `O(n)` | `O(1)` | [Notes](continuation-1821-1830.md) |
| [1828. Queries on Number of Points Inside a Circle](https://leetcode.com/problems/queries-on-number-of-points-inside-a-circle/) | `O(nq)` | `O(1)` | [Notes](continuation-1821-1830.md) |
| [1829. Maximum XOR for Each Query](https://leetcode.com/problems/maximum-xor-for-each-query/) | `O(n)` | `O(1)` | [Notes](continuation-1821-1830.md) |
| [1830. Minimum Number of Operations to Make String Sorted](https://leetcode.com/problems/minimum-number-of-operations-to-make-string-sorted/) | `O(26n)` | `O(n)` | [Notes](continuation-1821-1830.md) |
| [1832. Check if the Sentence Is Pangram](https://leetcode.com/problems/check-if-the-sentence-is-pangram/) | `O(n)` | `O(1)` | [Notes](continuation-1831-1840.md) |
| [1833. Maximum Ice Cream Bars](https://leetcode.com/problems/maximum-ice-cream-bars/) | `O(n log n)` | `O(n)` | [Notes](continuation-1831-1840.md) |
| [1834. Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/) | `O(n log n)` | `O(n)` | [Notes](continuation-1831-1840.md) |
| [1835. Find XOR Sum of All Pairs Bitwise AND](https://leetcode.com/problems/find-xor-sum-of-all-pairs-bitwise-and/) | `O(m+n)` | `O(1)` | [Notes](continuation-1831-1840.md) |
| [1837. Sum of Digits in Base K](https://leetcode.com/problems/sum-of-digits-in-base-k/) | `O(log_k n)` | `O(1)` | [Notes](continuation-1831-1840.md) |
| [1838. Frequency of the Most Frequent Element](https://leetcode.com/problems/frequency-of-the-most-frequent-element/) | `O(n log n)` | `O(n)` | [Notes](continuation-1831-1840.md) |
| [1839. Longest Substring Of All Vowels in Order](https://leetcode.com/problems/longest-substring-of-all-vowels-in-order/) | `O(n)` | `O(1)` | [Notes](continuation-1831-1840.md) |
| [1840. Maximum Building Height](https://leetcode.com/problems/maximum-building-height/) | `O(r log r)` | `O(r)` | [Notes](continuation-1831-1840.md) |
| [1844. Replace All Digits with Characters](https://leetcode.com/problems/replace-all-digits-with-characters/) | `O(n)` | `O(n)` | [Notes](continuation-1841-1850.md) |
| [1845. Seat Reservation Manager](https://leetcode.com/problems/seat-reservation-manager/) | `O(log n) per operation` | `O(n)` | [Notes](continuation-1841-1850.md) |
| [1846. Maximum Element After Decreasing and Rearranging](https://leetcode.com/problems/maximum-element-after-decreasing-and-rearranging/) | `O(n log n)` | `O(n)` | [Notes](continuation-1841-1850.md) |
| [1847. Closest Room](https://leetcode.com/problems/closest-room/) | `O((n+q) log(n+q))` | `O(n+q)` | [Notes](continuation-1841-1850.md) |
| [1848. Minimum Distance to the Target Element](https://leetcode.com/problems/minimum-distance-to-the-target-element/) | `O(n)` | `O(1)` | [Notes](continuation-1841-1850.md) |
| [1849. Splitting a String Into Descending Consecutive Values](https://leetcode.com/problems/splitting-a-string-into-descending-consecutive-values/) | `O(n³)` | `O(n)` | [Notes](continuation-1841-1850.md) |
| [1850. Minimum Adjacent Swaps to Reach the Kth Smallest Number](https://leetcode.com/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number/) | `O(kn+n²)` | `O(n)` | [Notes](continuation-1841-1850.md) |
| [1851. Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | `O((n+q) log(n+q))` | `O(n+q)` | [Notes](continuation-1851-1860.md) |
| [1854. Maximum Population Year](https://leetcode.com/problems/maximum-population-year/) | `O(n)` | `O(1)` | [Notes](continuation-1851-1860.md) |
| [1855. Maximum Distance Between a Pair of Values](https://leetcode.com/problems/maximum-distance-between-a-pair-of-values/) | `O(m+n)` | `O(1)` | [Notes](continuation-1851-1860.md) |
| [1856. Maximum Subarray Min-Product](https://leetcode.com/problems/maximum-subarray-min-product/) | `O(n)` | `O(n)` | [Notes](continuation-1851-1860.md) |
| [1857. Largest Color Value in a Directed Graph](https://leetcode.com/problems/largest-color-value-in-a-directed-graph/) | `O(26(n+m))` | `O(26n+m)` | [Notes](continuation-1851-1860.md) |
| [1859. Sorting the Sentence](https://leetcode.com/problems/sorting-the-sentence/) | `O(n)` | `O(n)` | [Notes](continuation-1851-1860.md) |
| [1860. Incremental Memory Leak](https://leetcode.com/problems/incremental-memory-leak/) | `O(sqrt(m1+m2))` | `O(1)` | [Notes](continuation-1851-1860.md) |
| [1861. Rotating the Box](https://leetcode.com/problems/rotating-the-box/) | `O(mn)` | `O(1)` | [Notes](continuation-1861-1870.md) |
| [1862. Sum of Floored Pairs](https://leetcode.com/problems/sum-of-floored-pairs/) | `O(M log M+n)` | `O(M)` | [Notes](continuation-1861-1870.md) |
| [1863. Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | `O(n)` | `O(1)` | [Notes](continuation-1861-1870.md) |
| [1864. Minimum Number of Swaps to Make the Binary String Alternating](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-binary-string-alternating/) | `O(n)` | `O(1)` | [Notes](continuation-1861-1870.md) |
| [1865. Finding Pairs With a Certain Sum](https://leetcode.com/problems/finding-pairs-with-a-certain-sum/) | `O(u1) count; O(1) add` | `O(n+m)` | [Notes](continuation-1861-1870.md) |
| [1866. Number of Ways to Rearrange Sticks With K Sticks Visible](https://leetcode.com/problems/number-of-ways-to-rearrange-sticks-with-k-sticks-visible/) | `O(nk)` | `O(k)` | [Notes](continuation-1861-1870.md) |
| [1869. Longer Contiguous Segments of Ones than Zeros](https://leetcode.com/problems/longer-contiguous-segments-of-ones-than-zeros/) | `O(n)` | `O(n)` | [Notes](continuation-1861-1870.md) |
| [1870. Minimum Speed to Arrive on Time](https://leetcode.com/problems/minimum-speed-to-arrive-on-time/) | `O(n log 10^7)` | `O(n) for the input slice` | [Notes](continuation-1861-1870.md) |
| [1871. Jump Game VII](https://leetcode.com/problems/jump-game-vii/) | `O(n)` | `O(n)` | [Notes](continuation-1871-1880.md) |
| [1872. Stone Game VIII](https://leetcode.com/problems/stone-game-viii/) | `O(n)` | `O(n)` | [Notes](continuation-1871-1880.md) |
| [1876. Substrings of Size Three with Distinct Characters](https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/) | `O(n)` | `O(1)` | [Notes](continuation-1871-1880.md) |
| [1877. Minimize Maximum Pair Sum in Array](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-1871-1880.md) |
| [1878. Get Biggest Three Rhombus Sums in a Grid](https://leetcode.com/problems/get-biggest-three-rhombus-sums-in-a-grid/) | `O(mn min(m,n)²)` | `O(1)` | [Notes](continuation-1871-1880.md) |
| [1879. Minimum XOR Sum of Two Arrays](https://leetcode.com/problems/minimum-xor-sum-of-two-arrays/) | `O(n 2^n)` | `O(2^n)` | [Notes](continuation-1871-1880.md) |
| [1880. Check if Word Equals Summation of Two Words](https://leetcode.com/problems/check-if-word-equals-summation-of-two-words/) | `O(n)` | `O(1)` | [Notes](continuation-1871-1880.md) |
| [1881. Maximum Value after Insertion](https://leetcode.com/problems/maximum-value-after-insertion/) | `O(n)` | `O(n)` | [Notes](continuation-1881-1890.md) |
| [1882. Process Tasks Using Servers](https://leetcode.com/problems/process-tasks-using-servers/) | `O((n+m) log n)` | `O(n)` | [Notes](continuation-1881-1890.md) |
| [1883. Minimum Skips to Arrive at Meeting On Time](https://leetcode.com/problems/minimum-skips-to-arrive-at-meeting-on-time/) | `O(n²)` | `O(n)` | [Notes](continuation-1881-1890.md) |
| [1884. Egg Drop With 2 Eggs and N Floors](https://leetcode.com/problems/egg-drop-with-2-eggs-and-n-floors/) | `O(1)` | `O(1)` | [Notes](continuation-1881-1890.md) |
| [1886. Determine Whether Matrix Can Be Obtained By Rotation](https://leetcode.com/problems/determine-whether-matrix-can-be-obtained-by-rotation/) | `O(n²)` | `O(n²)` | [Notes](continuation-1881-1890.md) |
| [1887. Reduction Operations to Make the Array Elements Equal](https://leetcode.com/problems/reduction-operations-to-make-the-array-elements-equal/) | `O(n log n)` | `O(n)` | [Notes](continuation-1881-1890.md) |
| [1888. Minimum Number of Flips to Make the Binary String Alternating](https://leetcode.com/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/) | `O(n)` | `O(n)` | [Notes](continuation-1881-1890.md) |
| [1889. Minimum Space Wasted From Packaging](https://leetcode.com/problems/minimum-space-wasted-from-packaging/) | `O(n log n + B log B + B log n)` | `O(n+B)` | [Notes](continuation-1881-1890.md) |
| [1893. Check if All the Integers in a Range Are Covered](https://leetcode.com/problems/check-if-all-the-integers-in-a-range-are-covered/) | `O(r+u)` | `O(u)` | [Notes](continuation-1891-1900.md) |
| [1894. Find the Student that Will Replace the Chalk](https://leetcode.com/problems/find-the-student-that-will-replace-the-chalk/) | `O(n)` | `O(1)` | [Notes](continuation-1891-1900.md) |
| [1895. Largest Magic Square](https://leetcode.com/problems/largest-magic-square/) | `O(mn min(m,n)²)` | `O(mn)` | [Notes](continuation-1891-1900.md) |
| [1896. Minimum Cost to Change the Final Value of Expression](https://leetcode.com/problems/minimum-cost-to-change-the-final-value-of-expression/) | `O(n)` | `O(n)` | [Notes](continuation-1891-1900.md) |
| [1897. Redistribute Characters to Make All Strings Equal](https://leetcode.com/problems/redistribute-characters-to-make-all-strings-equal/) | `O(n)` | `O(1)` | [Notes](continuation-1891-1900.md) |
| [1898. Maximum Number of Removable Characters](https://leetcode.com/problems/maximum-number-of-removable-characters/) | `O(n log r)` | `O(n)` | [Notes](continuation-1891-1900.md) |
| [1899. Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/) | `O(n)` | `O(1)` | [Notes](continuation-1891-1900.md) |
| [1900. The Earliest and Latest Rounds Where Players Compete](https://leetcode.com/problems/the-earliest-and-latest-rounds-where-players-compete/) | `O(n^5)` | `O(n^3)` | [Notes](continuation-1891-1900.md) |

## 1901-2000

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [1901. Find a Peak Element II](https://leetcode.com/problems/find-a-peak-element-ii/) | `O(m log n)` | `O(1)` | [Notes](continuation-1901-1910.md) |
| [1903. Largest Odd Number in String](https://leetcode.com/problems/largest-odd-number-in-string/) | `O(n)` | `O(1)` | [Notes](continuation-1901-1910.md) |
| [1904. The Number of Full Rounds You Have Played](https://leetcode.com/problems/the-number-of-full-rounds-you-have-played/) | `O(1)` | `O(1)` | [Notes](continuation-1901-1910.md) |
| [1905. Count Sub Islands](https://leetcode.com/problems/count-sub-islands/) | `O(mn)` | `O(mn)` | [Notes](continuation-1901-1910.md) |
| [1906. Minimum Absolute Difference Queries](https://leetcode.com/problems/minimum-absolute-difference-queries/) | `O(100(n+q))` | `O(100n)` | [Notes](continuation-1901-1910.md) |
| [1909. Remove One Element to Make the Array Strictly Increasing](https://leetcode.com/problems/remove-one-element-to-make-the-array-strictly-increasing/) | `O(n)` | `O(1)` | [Notes](continuation-1901-1910.md) |
| [1910. Remove All Occurrences of a Substring](https://leetcode.com/problems/remove-all-occurrences-of-a-substring/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-1901-1910.md) |
| [1911. Maximum Alternating Subsequence Sum](https://leetcode.com/problems/maximum-alternating-subsequence-sum/) | `O(n)` | `O(1)` | [Notes](continuation-1911-1920.md) |
| [1912. Design Movie Rental System](https://leetcode.com/problems/design-movie-rental-system/) | `O(log E) updates and amortized O(log E) per removed stale entry` | `O(E+Q)` | [Notes](continuation-1911-1920.md) |
| [1913. Maximum Product Difference Between Two Pairs](https://leetcode.com/problems/maximum-product-difference-between-two-pairs/) | `O(n log n)` | `O(n)` | [Notes](continuation-1911-1920.md) |
| [1914. Cyclically Rotating a Grid](https://leetcode.com/problems/cyclically-rotating-a-grid/) | `O(mn)` | `O(m+n)` | [Notes](continuation-1911-1920.md) |
| [1915. Number of Wonderful Substrings](https://leetcode.com/problems/number-of-wonderful-substrings/) | `O(10n)` | `O(1024)` | [Notes](continuation-1911-1920.md) |
| [1916. Count Ways to Build Rooms in an Ant Colony](https://leetcode.com/problems/count-ways-to-build-rooms-in-an-ant-colony/) | `O(n+log MOD)` | `O(n)` | [Notes](continuation-1911-1920.md) |
| [1920. Build Array from Permutation](https://leetcode.com/problems/build-array-from-permutation/) | `O(n)` | `O(1)` | [Notes](continuation-1911-1920.md) |
| [1921. Eliminate Maximum Number of Monsters](https://leetcode.com/problems/eliminate-maximum-number-of-monsters/) | `O(n log n)` | `O(n)` | [Notes](continuation-1921-1930.md) |
| [1922. Count Good Numbers](https://leetcode.com/problems/count-good-numbers/) | `O(log n)` | `O(1)` | [Notes](continuation-1921-1930.md) |
| [1923. Longest Common Subpath](https://leetcode.com/problems/longest-common-subpath/) | `O(S + m log m) expected` | `O(m)` | [Notes](continuation-1921-1930.md) |
| [1925. Count Square Sum Triples](https://leetcode.com/problems/count-square-sum-triples/) | `O(n²)` | `O(n)` | [Notes](continuation-1921-1930.md) |
| [1926. Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | `O(mn)` | `O(mn)` | [Notes](continuation-1921-1930.md) |
| [1927. Sum Game](https://leetcode.com/problems/sum-game/) | `O(n)` | `O(1)` | [Notes](continuation-1921-1930.md) |
| [1928. Minimum Cost to Reach Destination in Time](https://leetcode.com/problems/minimum-cost-to-reach-destination-in-time/) | `O(T(n+e))` | `O(Tn)` | [Notes](continuation-1921-1930.md) |
| [1929. Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/) | `O(n)` | `O(1)` | [Notes](continuation-1921-1930.md) |
| [1930. Unique Length-3 Palindromic Subsequences](https://leetcode.com/problems/unique-length-3-palindromic-subsequences/) | `O(26n)` | `O(n)` | [Notes](continuation-1921-1930.md) |
| [1931. Painting a Grid With Three Different Colors](https://leetcode.com/problems/painting-a-grid-with-three-different-colors/) | `O(n S²)` | `O(S²)` | [Notes](continuation-1931-1940.md) |
| [1932. Merge BSTs to Create Single BST](https://leetcode.com/problems/merge-bsts-to-create-single-bst/) | `O(n)` | `O(n)` | [Notes](continuation-1931-1940.md) |
| [1935. Maximum Number of Words You Can Type](https://leetcode.com/problems/maximum-number-of-words-you-can-type/) | `O(n)` | `O(n)` | [Notes](continuation-1931-1940.md) |
| [1936. Add Minimum Number of Rungs](https://leetcode.com/problems/add-minimum-number-of-rungs/) | `O(n)` | `O(1)` | [Notes](continuation-1931-1940.md) |
| [1937. Maximum Number of Points with Cost](https://leetcode.com/problems/maximum-number-of-points-with-cost/) | `O(mn)` | `O(n)` | [Notes](continuation-1931-1940.md) |
| [1938. Maximum Genetic Difference Query](https://leetcode.com/problems/maximum-genetic-difference-query/) | `O((n+q) B)` | `O(nB+q)` | [Notes](continuation-1931-1940.md) |
| [1941. Check if All Characters Have Equal Number of Occurrences](https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/) | `O(n)` | `O(1)` | [Notes](continuation-1941-1950.md) |
| [1942. The Number of the Smallest Unoccupied Chair](https://leetcode.com/problems/the-number-of-the-smallest-unoccupied-chair/) | `O(n log n)` | `O(n)` | [Notes](continuation-1941-1950.md) |
| [1943. Describe the Painting](https://leetcode.com/problems/describe-the-painting/) | `O(n log n)` | `O(n)` | [Notes](continuation-1941-1950.md) |
| [1944. Number of Visible People in a Queue](https://leetcode.com/problems/number-of-visible-people-in-a-queue/) | `O(n)` | `O(n)` | [Notes](continuation-1941-1950.md) |
| [1945. Sum of Digits of String After Convert](https://leetcode.com/problems/sum-of-digits-of-string-after-convert/) | `O(n+k log n)` | `O(1)` | [Notes](continuation-1941-1950.md) |
| [1946. Largest Number After Mutating Substring](https://leetcode.com/problems/largest-number-after-mutating-substring/) | `O(n)` | `O(n)` | [Notes](continuation-1941-1950.md) |
| [1947. Maximum Compatibility Score Sum](https://leetcode.com/problems/maximum-compatibility-score-sum/) | `O(m²n + m2^m)` | `O(m²+2^m)` | [Notes](continuation-1941-1950.md) |
| [1948. Delete Duplicate Folders in System](https://leetcode.com/problems/delete-duplicate-folders-in-system/) | `O(P log P)` | `O(P)` | [Notes](continuation-1941-1950.md) |
| [1952. Three Divisors](https://leetcode.com/problems/three-divisors/) | `O(n^(1/4))` | `O(1)` | [Notes](continuation-1951-1960.md) |
| [1953. Maximum Number of Weeks for Which You Can Work](https://leetcode.com/problems/maximum-number-of-weeks-for-which-you-can-work/) | `O(n)` | `O(1)` | [Notes](continuation-1951-1960.md) |
| [1954. Minimum Garden Perimeter to Collect Enough Apples](https://leetcode.com/problems/minimum-garden-perimeter-to-collect-enough-apples/) | `O(log A)` | `O(1)` | [Notes](continuation-1951-1960.md) |
| [1955. Count Number of Special Subsequences](https://leetcode.com/problems/count-number-of-special-subsequences/) | `O(n)` | `O(1)` | [Notes](continuation-1951-1960.md) |
| [1957. Delete Characters to Make Fancy String](https://leetcode.com/problems/delete-characters-to-make-fancy-string/) | `O(n)` | `O(n)` | [Notes](continuation-1951-1960.md) |
| [1958. Check if Move is Legal](https://leetcode.com/problems/check-if-move-is-legal/) | `O(1)` | `O(1)` | [Notes](continuation-1951-1960.md) |
| [1959. Minimum Total Space Wasted With K Resizing Operations](https://leetcode.com/problems/minimum-total-space-wasted-with-k-resizing-operations/) | `O(kn²)` | `O(n²)` | [Notes](continuation-1951-1960.md) |
| [1960. Maximum Product of the Length of Two Palindromic Substrings](https://leetcode.com/problems/maximum-product-of-the-length-of-two-palindromic-substrings/) | `O(n)` | `O(n)` | [Notes](continuation-1951-1960.md) |
| [1961. Check If String Is a Prefix of Array](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/) | `O(n)` | `O(1)` | [Notes](continuation-1961-1970.md) |
| [1962. Remove Stones to Minimize the Total](https://leetcode.com/problems/remove-stones-to-minimize-the-total/) | `O(n+k log n)` | `O(n)` | [Notes](continuation-1961-1970.md) |
| [1963. Minimum Number of Swaps to Make the String Balanced](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/) | `O(n)` | `O(1)` | [Notes](continuation-1961-1970.md) |
| [1964. Find the Longest Valid Obstacle Course at Each Position](https://leetcode.com/problems/find-the-longest-valid-obstacle-course-at-each-position/) | `O(n log n)` | `O(n)` | [Notes](continuation-1961-1970.md) |
| [1967. Number of Strings That Appear as Substrings in Word](https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/) | `O(sum(len(word)*len(pattern)))` | `O(1)` | [Notes](continuation-1961-1970.md) |
| [1968. Array With Elements Not Equal to Average of Neighbors](https://leetcode.com/problems/array-with-elements-not-equal-to-average-of-neighbors/) | `O(n log n)` | `O(n)` | [Notes](continuation-1961-1970.md) |
| [1969. Minimum Non-Zero Product of the Array Elements](https://leetcode.com/problems/minimum-non-zero-product-of-the-array-elements/) | `O(p)` | `O(1)` | [Notes](continuation-1961-1970.md) |
| [1970. Last Day Where You Can Still Cross](https://leetcode.com/problems/last-day-where-you-can-still-cross/) | `O(rc alpha(rc))` | `O(rc)` | [Notes](continuation-1961-1970.md) |
| [1971. Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | `O((n+m) alpha(n))` | `O(n)` | [Notes](continuation-1971-1980.md) |
| [1974. Minimum Time to Type Word Using Special Typewriter](https://leetcode.com/problems/minimum-time-to-type-word-using-special-typewriter/) | `O(n)` | `O(1)` | [Notes](continuation-1971-1980.md) |
| [1975. Maximum Matrix Sum](https://leetcode.com/problems/maximum-matrix-sum/) | `O(n²)` | `O(1)` | [Notes](continuation-1971-1980.md) |
| [1976. Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/) | `O((n+m) log n)` | `O(n+m)` | [Notes](continuation-1971-1980.md) |
| [1977. Number of Ways to Separate Numbers](https://leetcode.com/problems/number-of-ways-to-separate-numbers/) | `O(n²)` | `O(n²)` | [Notes](continuation-1971-1980.md) |
| [1979. Find Greatest Common Divisor of Array](https://leetcode.com/problems/find-greatest-common-divisor-of-array/) | `O(n + log M)` | `O(1)` | [Notes](continuation-1971-1980.md) |
| [1980. Find Unique Binary String](https://leetcode.com/problems/find-unique-binary-string/) | `O(n)` | `O(n)` | [Notes](continuation-1971-1980.md) |
| [1981. Minimize the Difference Between Target and Chosen Elements](https://leetcode.com/problems/minimize-the-difference-between-target-and-chosen-elements/) | `O(mnS/w + S)` | `O(S/w)` | [Notes](continuation-1981-1990.md) |
| [1982. Find Array Given Subset Sums](https://leetcode.com/problems/find-array-given-subset-sums/) | `O(n 2^n)` | `O(2^n)` | [Notes](continuation-1981-1990.md) |
| [1984. Minimum Difference Between Highest and Lowest of K Scores](https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores/) | `O(n log n)` | `O(n)` | [Notes](continuation-1981-1990.md) |
| [1985. Find the Kth Largest Integer in the Array](https://leetcode.com/problems/find-the-kth-largest-integer-in-the-array/) | `O(n log n L)` | `O(n)` | [Notes](continuation-1981-1990.md) |
| [1986. Minimum Number of Work Sessions to Finish the Tasks](https://leetcode.com/problems/minimum-number-of-work-sessions-to-finish-the-tasks/) | `O(n 2^n)` | `O(2^n)` | [Notes](continuation-1981-1990.md) |
| [1987. Number of Unique Good Subsequences](https://leetcode.com/problems/number-of-unique-good-subsequences/) | `O(n)` | `O(1)` | [Notes](continuation-1981-1990.md) |
| [1991. Find the Middle Index in Array](https://leetcode.com/problems/find-the-middle-index-in-array/) | `O(n)` | `O(1)` | [Notes](continuation-1991-2000.md) |
| [1992. Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland/) | `O(mn)` | `O(1)` | [Notes](continuation-1991-2000.md) |
| [1993. Operations on Tree](https://leetcode.com/problems/operations-on-tree/) | `O(n) per upgrade; O(1) per lock/unlock` | `O(n)` | [Notes](continuation-1991-2000.md) |
| [1994. The Number of Good Subsets](https://leetcode.com/problems/the-number-of-good-subsets/) | `O(n + 30*2^10)` | `O(2^10)` | [Notes](continuation-1991-2000.md) |
| [1995. Count Special Quadruplets](https://leetcode.com/problems/count-special-quadruplets/) | `O(n²)` | `O(n²)` | [Notes](continuation-1991-2000.md) |
| [1996. The Number of Weak Characters in the Game](https://leetcode.com/problems/the-number-of-weak-characters-in-the-game/) | `O(n log n)` | `O(n)` | [Notes](continuation-1991-2000.md) |
| [1997. First Day Where You Have Been in All the Rooms](https://leetcode.com/problems/first-day-where-you-have-been-in-all-the-rooms/) | `O(n)` | `O(n)` | [Notes](continuation-1991-2000.md) |
| [1998. GCD Sort of an Array](https://leetcode.com/problems/gcd-sort-of-an-array/) | `O(M log log M + n log n + n log M alpha(M))` | `O(M+n)` | [Notes](continuation-1991-2000.md) |
| [2000. Reverse Prefix of Word](https://leetcode.com/problems/reverse-prefix-of-word/) | `O(n)` | `O(n)` | [Notes](continuation-1991-2000.md) |

## 2001-2100

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2001. Number of Pairs of Interchangeable Rectangles](https://leetcode.com/problems/number-of-pairs-of-interchangeable-rectangles/) | `O(n log M)` | `O(n)` | [Notes](continuation-2001-2010.md) |
| [2002. Maximum Product of the Length of Two Palindromic Subsequences](https://leetcode.com/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/) | `O(n 2^n)` | `O(2^n)` | [Notes](continuation-2001-2010.md) |
| [2003. Smallest Missing Genetic Value in Each Subtree](https://leetcode.com/problems/smallest-missing-genetic-value-in-each-subtree/) | `O(n)` | `O(n)` | [Notes](continuation-2001-2010.md) |
| [2006. Count Number of Pairs With Absolute Difference K](https://leetcode.com/problems/count-number-of-pairs-with-absolute-difference-k/) | `O(n)` | `O(n)` | [Notes](continuation-2001-2010.md) |
| [2007. Find Original Array From Doubled Array](https://leetcode.com/problems/find-original-array-from-doubled-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-2001-2010.md) |
| [2008. Maximum Earnings From Taxi](https://leetcode.com/problems/maximum-earnings-from-taxi/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2001-2010.md) |
| [2009. Minimum Number of Operations to Make Array Continuous](https://leetcode.com/problems/minimum-number-of-operations-to-make-array-continuous/) | `O(n log n)` | `O(n)` | [Notes](continuation-2001-2010.md) |
| [2011. Final Value of Variable After Performing Operations](https://leetcode.com/problems/final-value-of-variable-after-performing-operations/) | `O(n)` | `O(1)` | [Notes](continuation-2011-2020.md) |
| [2012. Sum of Beauty in the Array](https://leetcode.com/problems/sum-of-beauty-in-the-array/) | `O(n)` | `O(n)` | [Notes](continuation-2011-2020.md) |
| [2013. Detect Squares](https://leetcode.com/problems/detect-squares/) | `O(U) per count; O(1) per add` | `O(P)` | [Notes](continuation-2011-2020.md) |
| [2014. Longest Subsequence Repeated k Times](https://leetcode.com/problems/longest-subsequence-repeated-k-times/) | `O(n B)` | `O(B L)` | [Notes](continuation-2011-2020.md) |
| [2016. Maximum Difference Between Increasing Elements](https://leetcode.com/problems/maximum-difference-between-increasing-elements/) | `O(n)` | `O(1)` | [Notes](continuation-2011-2020.md) |
| [2017. Grid Game](https://leetcode.com/problems/grid-game/) | `O(n)` | `O(1)` | [Notes](continuation-2011-2020.md) |
| [2018. Check if Word Can Be Placed In Crossword](https://leetcode.com/problems/check-if-word-can-be-placed-in-crossword/) | `O(mn)` | `O(max(m,n)+len(word))` | [Notes](continuation-2011-2020.md) |
| [2019. The Score of Students Solving Math Expression](https://leetcode.com/problems/the-score-of-students-solving-math-expression/) | `O(m³ V²)` | `O(m² V)` | [Notes](continuation-2011-2020.md) |
| [2022. Convert 1D Array Into 2D Array](https://leetcode.com/problems/convert-1d-array-into-2d-array/) | `O(mn)` | `O(mn)` | [Notes](continuation-2021-2030.md) |
| [2023. Number of Pairs of Strings With Concatenation Equal to Target](https://leetcode.com/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/) | `O(nL+T²)` | `O(n)` | [Notes](continuation-2021-2030.md) |
| [2024. Maximize the Confusion of an Exam](https://leetcode.com/problems/maximize-the-confusion-of-an-exam/) | `O(n)` | `O(1)` | [Notes](continuation-2021-2030.md) |
| [2025. Maximum Number of Ways to Partition an Array](https://leetcode.com/problems/maximum-number-of-ways-to-partition-an-array/) | `O(n)` | `O(n)` | [Notes](continuation-2021-2030.md) |
| [2027. Minimum Moves to Convert String](https://leetcode.com/problems/minimum-moves-to-convert-string/) | `O(n)` | `O(1)` | [Notes](continuation-2021-2030.md) |
| [2028. Find Missing Observations](https://leetcode.com/problems/find-missing-observations/) | `O(m+n)` | `O(n)` | [Notes](continuation-2021-2030.md) |
| [2029. Stone Game IX](https://leetcode.com/problems/stone-game-ix/) | `O(n)` | `O(1)` | [Notes](continuation-2021-2030.md) |
| [2030. Smallest K-Length Subsequence With Occurrences of a Letter](https://leetcode.com/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/) | `O(n)` | `O(k)` | [Notes](continuation-2021-2030.md) |
| [2032. Two Out of Three](https://leetcode.com/problems/two-out-of-three/) | `O(n)` | `O(U)` | [Notes](continuation-2031-2040.md) |
| [2033. Minimum Operations to Make a Uni-Value Grid](https://leetcode.com/problems/minimum-operations-to-make-a-uni-value-grid/) | `O(N log N)` | `O(N)` | [Notes](continuation-2031-2040.md) |
| [2034. Stock Price Fluctuation](https://leetcode.com/problems/stock-price-fluctuation/) | `O(log n) amortized per update/query` | `O(n)` | [Notes](continuation-2031-2040.md) |
| [2035. Partition Array Into Two Arrays to Minimize Sum Difference](https://leetcode.com/problems/partition-array-into-two-arrays-to-minimize-sum-difference/) | `O(n 2^n)` | `O(2^n)` | [Notes](continuation-2031-2040.md) |
| [2037. Minimum Number of Moves to Seat Everyone](https://leetcode.com/problems/minimum-number-of-moves-to-seat-everyone/) | `O(n log n)` | `O(n)` | [Notes](continuation-2031-2040.md) |
| [2038. Remove Colored Pieces if Both Neighbors are the Same Color](https://leetcode.com/problems/remove-colored-pieces-if-both-neighbors-are-the-same-color/) | `O(n)` | `O(1)` | [Notes](continuation-2031-2040.md) |
| [2039. The Time When the Network Becomes Idle](https://leetcode.com/problems/the-time-when-the-network-becomes-idle/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2031-2040.md) |
| [2040. Kth Smallest Product of Two Sorted Arrays](https://leetcode.com/problems/kth-smallest-product-of-two-sorted-arrays/) | `O(min(m,n) log(max(m,n)) log R)` | `O(1)` | [Notes](continuation-2031-2040.md) |
| [2042. Check if Numbers Are Ascending in a Sentence](https://leetcode.com/problems/check-if-numbers-are-ascending-in-a-sentence/) | `O(n)` | `O(n)` | [Notes](continuation-2041-2050.md) |
| [2043. Simple Bank System](https://leetcode.com/problems/simple-bank-system/) | `O(1) per operation` | `O(n)` | [Notes](continuation-2041-2050.md) |
| [2044. Count Number of Maximum Bitwise-OR Subsets](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/) | `O(nU)` | `O(U)` | [Notes](continuation-2041-2050.md) |
| [2045. Second Minimum Time to Reach Destination](https://leetcode.com/problems/second-minimum-time-to-reach-destination/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2041-2050.md) |
| [2047. Number of Valid Words in a Sentence](https://leetcode.com/problems/number-of-valid-words-in-a-sentence/) | `O(n)` | `O(n)` | [Notes](continuation-2041-2050.md) |
| [2048. Next Greater Numerically Balanced Number](https://leetcode.com/problems/next-greater-numerically-balanced-number/) | `O(2^L + L P)` | `O(L)` | [Notes](continuation-2041-2050.md) |
| [2049. Count Nodes With the Highest Score](https://leetcode.com/problems/count-nodes-with-the-highest-score/) | `O(n)` | `O(n)` | [Notes](continuation-2041-2050.md) |
| [2050. Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2041-2050.md) |
| [2053. Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/) | `O(nL)` | `O(n)` | [Notes](continuation-2051-2060.md) |
| [2054. Two Best Non-Overlapping Events](https://leetcode.com/problems/two-best-non-overlapping-events/) | `O(n log n)` | `O(n)` | [Notes](continuation-2051-2060.md) |
| [2055. Plates Between Candles](https://leetcode.com/problems/plates-between-candles/) | `O(n+q)` | `O(n)` | [Notes](continuation-2051-2060.md) |
| [2056. Number of Valid Move Combinations On Chessboard](https://leetcode.com/problems/number-of-valid-move-combinations-on-chessboard/) | `O(n M^n)` | `O(nM)` | [Notes](continuation-2051-2060.md) |
| [2057. Smallest Index With Equal Value](https://leetcode.com/problems/smallest-index-with-equal-value/) | `O(n)` | `O(1)` | [Notes](continuation-2051-2060.md) |
| [2058. Find the Minimum and Maximum Number of Nodes Between Critical Points](https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) | `O(n)` | `O(1)` | [Notes](continuation-2051-2060.md) |
| [2059. Minimum Operations to Convert Number](https://leetcode.com/problems/minimum-operations-to-convert-number/) | `O(1001n)` | `O(1001)` | [Notes](continuation-2051-2060.md) |
| [2060. Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) | `O(mnD)` | `O(mnD)` | [Notes](continuation-2051-2060.md) |
| [2062. Count Vowel Substrings of a String](https://leetcode.com/problems/count-vowel-substrings-of-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-2061-2070.md) |
| [2063. Vowels of All Substrings](https://leetcode.com/problems/vowels-of-all-substrings/) | `O(n)` | `O(1)` | [Notes](continuation-2061-2070.md) |
| [2064. Minimized Maximum of Products Distributed to Any Store](https://leetcode.com/problems/minimized-maximum-of-products-distributed-to-any-store/) | `O(m log M)` | `O(1)` | [Notes](continuation-2061-2070.md) |
| [2065. Maximum Path Quality of a Graph](https://leetcode.com/problems/maximum-path-quality-of-a-graph/) | `O(n+m+4^D)` | `O(n+m+D)` | [Notes](continuation-2061-2070.md) |
| [2068. Check Whether Two Strings are Almost Equivalent](https://leetcode.com/problems/check-whether-two-strings-are-almost-equivalent/) | `O(n)` | `O(1)` | [Notes](continuation-2061-2070.md) |
| [2069. Walking Robot Simulation II](https://leetcode.com/problems/walking-robot-simulation-ii/) | `O(1) per operation` | `O(1)` | [Notes](continuation-2061-2070.md) |
| [2070. Most Beautiful Item for Each Query](https://leetcode.com/problems/most-beautiful-item-for-each-query/) | `O(n log n+q log n)` | `O(n)` | [Notes](continuation-2061-2070.md) |
| [2071. Maximum Number of Tasks You Can Assign](https://leetcode.com/problems/maximum-number-of-tasks-you-can-assign/) | `O(n log n + m log m + K log K)` | `O(K+n+m)` | [Notes](continuation-2071-2080.md) |
| [2073. Time Needed to Buy Tickets](https://leetcode.com/problems/time-needed-to-buy-tickets/) | `O(n)` | `O(1)` | [Notes](continuation-2071-2080.md) |
| [2074. Reverse Nodes in Even Length Groups](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/) | `O(n)` | `O(1)` | [Notes](continuation-2071-2080.md) |
| [2075. Decode the Slanted Ciphertext](https://leetcode.com/problems/decode-the-slanted-ciphertext/) | `O(n)` | `O(n)` | [Notes](continuation-2071-2080.md) |
| [2076. Process Restricted Friend Requests](https://leetcode.com/problems/process-restricted-friend-requests/) | `O((n+q(r+1)) alpha(n))` | `O(n)` | [Notes](continuation-2071-2080.md) |
| [2078. Two Furthest Houses With Different Colors](https://leetcode.com/problems/two-furthest-houses-with-different-colors/) | `O(n)` | `O(1)` | [Notes](continuation-2071-2080.md) |
| [2079. Watering Plants](https://leetcode.com/problems/watering-plants/) | `O(n)` | `O(1)` | [Notes](continuation-2071-2080.md) |
| [2080. Range Frequency Queries](https://leetcode.com/problems/range-frequency-queries/) | `O(n) build; O(log n) per query` | `O(n)` | [Notes](continuation-2071-2080.md) |
| [2081. Sum of k-Mirror Numbers](https://leetcode.com/problems/sum-of-k-mirror-numbers/) | `O(P log M)` | `O(log M)` | [Notes](continuation-2081-2090.md) |
| [2085. Count Common Words With One Occurrence](https://leetcode.com/problems/count-common-words-with-one-occurrence/) | `O(nL+mL)` | `O(n+m)` | [Notes](continuation-2081-2090.md) |
| [2086. Minimum Number of Food Buckets to Feed the Hamsters](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/) | `O(n)` | `O(n)` | [Notes](continuation-2081-2090.md) |
| [2087. Minimum Cost Homecoming of a Robot in a Grid](https://leetcode.com/problems/minimum-cost-homecoming-of-a-robot-in-a-grid/) | `O(deltaRow+deltaCol)` | `O(1)` | [Notes](continuation-2081-2090.md) |
| [2088. Count Fertile Pyramids in a Land](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/) | `O(mn)` | `O(n)` | [Notes](continuation-2081-2090.md) |
| [2089. Find Target Indices After Sorting Array](https://leetcode.com/problems/find-target-indices-after-sorting-array/) | `O(n)` | `O(1)` | [Notes](continuation-2081-2090.md) |
| [2090. K Radius Subarray Averages](https://leetcode.com/problems/k-radius-subarray-averages/) | `O(n)` | `O(1)` | [Notes](continuation-2081-2090.md) |
| [2091. Removing Minimum and Maximum From Array](https://leetcode.com/problems/removing-minimum-and-maximum-from-array/) | `O(n)` | `O(1)` | [Notes](continuation-2091-2100.md) |
| [2092. Find All People With Secret](https://leetcode.com/problems/find-all-people-with-secret/) | `O(n+m log m)` | `O(n+m)` | [Notes](continuation-2091-2100.md) |
| [2094. Finding 3-Digit Even Numbers](https://leetcode.com/problems/finding-3-digit-even-numbers/) | `O(n)` | `O(1)` | [Notes](continuation-2091-2100.md) |
| [2095. Delete the Middle Node of a Linked List](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | `O(n)` | `O(1)` | [Notes](continuation-2091-2100.md) |
| [2096. Step-By-Step Directions From a Binary Tree Node to Another](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another/) | `O(n)` | `O(n)` | [Notes](continuation-2091-2100.md) |
| [2097. Valid Arrangement of Pairs](https://leetcode.com/problems/valid-arrangement-of-pairs/) | `O(n)` | `O(n)` | [Notes](continuation-2091-2100.md) |
| [2099. Find Subsequence of Length K With the Largest Sum](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/) | `O(n log n)` | `O(n)` | [Notes](continuation-2091-2100.md) |
| [2100. Find Good Days to Rob the Bank](https://leetcode.com/problems/find-good-days-to-rob-the-bank/) | `O(n)` | `O(n)` | [Notes](continuation-2091-2100.md) |

## 2101-2200

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2101. Detonate the Maximum Bombs](https://leetcode.com/problems/detonate-the-maximum-bombs/) | `O(n(n+m))` | `O(n+m)` | [Notes](continuation-2101-2110.md) |
| [2102. Sequentially Ordinal Rank Tracker](https://leetcode.com/problems/sequentially-ordinal-rank-tracker/) | `O(log n) per operation` | `O(n)` | [Notes](continuation-2101-2110.md) |
| [2103. Rings and Rods](https://leetcode.com/problems/rings-and-rods/) | `O(n)` | `O(1)` | [Notes](continuation-2101-2110.md) |
| [2104. Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges/) | `O(n)` | `O(n)` | [Notes](continuation-2101-2110.md) |
| [2105. Watering Plants II](https://leetcode.com/problems/watering-plants-ii/) | `O(n)` | `O(1)` | [Notes](continuation-2101-2110.md) |
| [2106. Maximum Fruits Harvested After at Most K Steps](https://leetcode.com/problems/maximum-fruits-harvested-after-at-most-k-steps/) | `O(n)` | `O(1)` | [Notes](continuation-2101-2110.md) |
| [2108. Find First Palindromic String in the Array](https://leetcode.com/problems/find-first-palindromic-string-in-the-array/) | `O(total characters)` | `O(max word length)` | [Notes](continuation-2101-2110.md) |
| [2109. Adding Spaces to a String](https://leetcode.com/problems/adding-spaces-to-a-string/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2101-2110.md) |
| [2110. Number of Smooth Descent Periods of a Stock](https://leetcode.com/problems/number-of-smooth-descent-periods-of-a-stock/) | `O(n)` | `O(1)` | [Notes](continuation-2101-2110.md) |
| [2111. Minimum Operations to Make the Array K-Increasing](https://leetcode.com/problems/minimum-operations-to-make-the-array-k-increasing/) | `O(n log(n/k+1))` | `O(n/k+1)` | [Notes](continuation-2111-2120.md) |
| [2114. Maximum Number of Words Found in Sentences](https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/) | `O(total characters)` | `O(1)` | [Notes](continuation-2111-2120.md) |
| [2115. Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | `O(S+R+I)` | `O(S+R+I)` | [Notes](continuation-2111-2120.md) |
| [2116. Check if a Parentheses String Can Be Valid](https://leetcode.com/problems/check-if-a-parentheses-string-can-be-valid/) | `O(n)` | `O(1)` | [Notes](continuation-2111-2120.md) |
| [2117. Abbreviating the Product of a Range](https://leetcode.com/problems/abbreviating-the-product-of-a-range/) | `Depends on big-integer arithmetic` | `O(B) bits` | [Notes](continuation-2111-2120.md) |
| [2119. A Number After a Double Reversal](https://leetcode.com/problems/a-number-after-a-double-reversal/) | `O(1)` | `O(1)` | [Notes](continuation-2111-2120.md) |
| [2120. Execution of All Suffix Instructions Staying in a Grid](https://leetcode.com/problems/execution-of-all-suffix-instructions-staying-in-a-grid/) | `O(m²)` | `O(1)` | [Notes](continuation-2111-2120.md) |
| [2121. Intervals Between Identical Elements](https://leetcode.com/problems/intervals-between-identical-elements/) | `O(n)` | `O(U)` | [Notes](continuation-2121-2130.md) |
| [2122. Recover the Original Array](https://leetcode.com/problems/recover-the-original-array/) | `O(n²+n log n)` | `O(n)` | [Notes](continuation-2121-2130.md) |
| [2124. Check if All A's Appears Before All B's](https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/) | `O(n)` | `O(1)` | [Notes](continuation-2121-2130.md) |
| [2125. Number of Laser Beams in a Bank](https://leetcode.com/problems/number-of-laser-beams-in-a-bank/) | `O(mn)` | `O(1)` | [Notes](continuation-2121-2130.md) |
| [2126. Destroying Asteroids](https://leetcode.com/problems/destroying-asteroids/) | `O(n log n)` | `O(n)` | [Notes](continuation-2121-2130.md) |
| [2127. Maximum Employees to Be Invited to a Meeting](https://leetcode.com/problems/maximum-employees-to-be-invited-to-a-meeting/) | `O(n)` | `O(n)` | [Notes](continuation-2121-2130.md) |
| [2129. Capitalize the Title](https://leetcode.com/problems/capitalize-the-title/) | `O(n)` | `O(n)` | [Notes](continuation-2121-2130.md) |
| [2130. Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | `O(n)` | `O(n)` | [Notes](continuation-2121-2130.md) |
| [2131. Longest Palindrome by Concatenating Two Letter Words](https://leetcode.com/problems/longest-palindrome-by-concatenating-two-letter-words/) | `O(n)` | `O(1)` | [Notes](continuation-2131-2140.md) |
| [2132. Stamping the Grid](https://leetcode.com/problems/stamping-the-grid/) | `O(mn)` | `O(mn)` | [Notes](continuation-2131-2140.md) |
| [2133. Check if Every Row and Column Contains All Numbers](https://leetcode.com/problems/check-if-every-row-and-column-contains-all-numbers/) | `O(n²)` | `O(n)` | [Notes](continuation-2131-2140.md) |
| [2134. Minimum Swaps to Group All 1's Together II](https://leetcode.com/problems/minimum-swaps-to-group-all-1s-together-ii/) | `O(n)` | `O(1)` | [Notes](continuation-2131-2140.md) |
| [2135. Count Words Obtained After Adding a Letter](https://leetcode.com/problems/count-words-obtained-after-adding-a-letter/) | `O(total characters)` | `O(S)` | [Notes](continuation-2131-2140.md) |
| [2136. Earliest Possible Day of Full Bloom](https://leetcode.com/problems/earliest-possible-day-of-full-bloom/) | `O(n log n)` | `O(n)` | [Notes](continuation-2131-2140.md) |
| [2138. Divide a String Into Groups of Size k](https://leetcode.com/problems/divide-a-string-into-groups-of-size-k/) | `O(n+k)` | `O(n+k)` | [Notes](continuation-2131-2140.md) |
| [2139. Minimum Moves to Reach Target Score](https://leetcode.com/problems/minimum-moves-to-reach-target-score/) | `O(log target)` | `O(1)` | [Notes](continuation-2131-2140.md) |
| [2140. Solving Questions With Brainpower](https://leetcode.com/problems/solving-questions-with-brainpower/) | `O(n)` | `O(n)` | [Notes](continuation-2131-2140.md) |
| [2141. Maximum Running Time of N Computers](https://leetcode.com/problems/maximum-running-time-of-n-computers/) | `O(m log(sum/n+1))` | `O(1)` | [Notes](continuation-2141-2150.md) |
| [2144. Minimum Cost of Buying Candies With Discount](https://leetcode.com/problems/minimum-cost-of-buying-candies-with-discount/) | `O(n log n)` | `O(n)` | [Notes](continuation-2141-2150.md) |
| [2145. Count the Hidden Sequences](https://leetcode.com/problems/count-the-hidden-sequences/) | `O(n)` | `O(1)` | [Notes](continuation-2141-2150.md) |
| [2146. K Highest Ranked Items Within a Price Range](https://leetcode.com/problems/k-highest-ranked-items-within-a-price-range/) | `O(mn log(mn))` | `O(mn)` | [Notes](continuation-2141-2150.md) |
| [2147. Number of Ways to Divide a Long Corridor](https://leetcode.com/problems/number-of-ways-to-divide-a-long-corridor/) | `O(n)` | `O(1)` | [Notes](continuation-2141-2150.md) |
| [2148. Count Elements With Strictly Smaller and Greater Elements](https://leetcode.com/problems/count-elements-with-strictly-smaller-and-greater-elements/) | `O(n)` | `O(1)` | [Notes](continuation-2141-2150.md) |
| [2149. Rearrange Array Elements by Sign](https://leetcode.com/problems/rearrange-array-elements-by-sign/) | `O(n)` | `O(1)` | [Notes](continuation-2141-2150.md) |
| [2150. Find All Lonely Numbers in the Array](https://leetcode.com/problems/find-all-lonely-numbers-in-the-array/) | `O(n)` | `O(n)` | [Notes](continuation-2141-2150.md) |
| [2151. Maximum Good People Based on Statements](https://leetcode.com/problems/maximum-good-people-based-on-statements/) | `O(n 2^n+n²)` | `O(n)` | [Notes](continuation-2151-2160.md) |
| [2154. Keep Multiplying Found Values by Two](https://leetcode.com/problems/keep-multiplying-found-values-by-two/) | `O(n)` | `O(n)` | [Notes](continuation-2151-2160.md) |
| [2155. All Divisions With the Highest Score of a Binary Array](https://leetcode.com/problems/all-divisions-with-the-highest-score-of-a-binary-array/) | `O(n)` | `O(1)` | [Notes](continuation-2151-2160.md) |
| [2156. Find Substring With Given Hash Value](https://leetcode.com/problems/find-substring-with-given-hash-value/) | `O(n+log k)` | `O(1)` | [Notes](continuation-2151-2160.md) |
| [2157. Groups of Strings](https://leetcode.com/problems/groups-of-strings/) | `O(C+26U alpha(U))` | `O(26U)` | [Notes](continuation-2151-2160.md) |
| [2160. Minimum Sum of Four Digit Number After Splitting Digits](https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/) | `O(1)` | `O(1)` | [Notes](continuation-2151-2160.md) |
| [2161. Partition Array According to Given Pivot](https://leetcode.com/problems/partition-array-according-to-given-pivot/) | `O(n)` | `O(n)` | [Notes](continuation-2161-2170.md) |
| [2162. Minimum Cost to Set Cooking Time](https://leetcode.com/problems/minimum-cost-to-set-cooking-time/) | `O(1)` | `O(1)` | [Notes](continuation-2161-2170.md) |
| [2163. Minimum Difference in Sums After Removal of Elements](https://leetcode.com/problems/minimum-difference-in-sums-after-removal-of-elements/) | `O(n log n)` | `O(n)` | [Notes](continuation-2161-2170.md) |
| [2164. Sort Even and Odd Indices Independently](https://leetcode.com/problems/sort-even-and-odd-indices-independently/) | `O(n log n)` | `O(n)` | [Notes](continuation-2161-2170.md) |
| [2165. Smallest Value of the Rearranged Number](https://leetcode.com/problems/smallest-value-of-the-rearranged-number/) | `O(d log d)` | `O(d)` | [Notes](continuation-2161-2170.md) |
| [2166. Design Bitset](https://leetcode.com/problems/design-bitset/) | `O(1) per update or count; O(n) to serialize` | `O(n)` | [Notes](continuation-2161-2170.md) |
| [2167. Minimum Time to Remove All Cars Containing Illegal Goods](https://leetcode.com/problems/minimum-time-to-remove-all-cars-containing-illegal-goods/) | `O(n)` | `O(1)` | [Notes](continuation-2161-2170.md) |
| [2169. Count Operations to Obtain Zero](https://leetcode.com/problems/count-operations-to-obtain-zero/) | `O(log(max(a,b)+1))` | `O(1)` | [Notes](continuation-2161-2170.md) |
| [2170. Minimum Operations to Make the Array Alternating](https://leetcode.com/problems/minimum-operations-to-make-the-array-alternating/) | `O(n)` | `O(n)` | [Notes](continuation-2161-2170.md) |
| [2171. Removing Minimum Number of Magic Beans](https://leetcode.com/problems/removing-minimum-number-of-magic-beans/) | `O(n log n)` | `O(n)` | [Notes](continuation-2171-2180.md) |
| [2172. Maximum AND Sum of Array](https://leetcode.com/problems/maximum-and-sum-of-array/) | `O(m 3^m)` | `O(3^m)` | [Notes](continuation-2171-2180.md) |
| [2176. Count Equal and Divisible Pairs in an Array](https://leetcode.com/problems/count-equal-and-divisible-pairs-in-an-array/) | `O(n²)` | `O(n)` | [Notes](continuation-2171-2180.md) |
| [2177. Find Three Consecutive Integers That Sum to a Given Number](https://leetcode.com/problems/find-three-consecutive-integers-that-sum-to-a-given-number/) | `O(1)` | `O(1)` | [Notes](continuation-2171-2180.md) |
| [2178. Maximum Split of Positive Even Integers](https://leetcode.com/problems/maximum-split-of-positive-even-integers/) | `O(sqrt(S))` | `O(1)` | [Notes](continuation-2171-2180.md) |
| [2179. Count Good Triplets in an Array](https://leetcode.com/problems/count-good-triplets-in-an-array/) | `O(n log n)` | `O(n)` | [Notes](continuation-2171-2180.md) |
| [2180. Count Integers With Even Digit Sum](https://leetcode.com/problems/count-integers-with-even-digit-sum/) | `O(log n)` | `O(log n)` | [Notes](continuation-2171-2180.md) |
| [2181. Merge Nodes in Between Zeros](https://leetcode.com/problems/merge-nodes-in-between-zeros/) | `O(n)` | `O(1)` | [Notes](continuation-2181-2190.md) |
| [2182. Construct String With Repeat Limit](https://leetcode.com/problems/construct-string-with-repeat-limit/) | `O(n)` | `O(n)` | [Notes](continuation-2181-2190.md) |
| [2183. Count Array Pairs Divisible by K](https://leetcode.com/problems/count-array-pairs-divisible-by-k/) | `O(n log k + D²)` | `O(D)` | [Notes](continuation-2181-2190.md) |
| [2185. Counting Words With a Given Prefix](https://leetcode.com/problems/counting-words-with-a-given-prefix/) | `O(nP)` | `O(1)` | [Notes](continuation-2181-2190.md) |
| [2186. Minimum Number of Steps to Make Two Strings Anagram II](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram-ii/) | `O(n+m)` | `O(1)` | [Notes](continuation-2181-2190.md) |
| [2187. Minimum Time to Complete Trips](https://leetcode.com/problems/minimum-time-to-complete-trips/) | `O(n log T)` | `O(1)` | [Notes](continuation-2181-2190.md) |
| [2188. Minimum Time to Finish the Race](https://leetcode.com/problems/minimum-time-to-finish-the-race/) | `O((n+L)D)` | `O(L+D)` | [Notes](continuation-2181-2190.md) |
| [2190. Most Frequent Number Following Key In an Array](https://leetcode.com/problems/most-frequent-number-following-key-in-an-array/) | `O(n)` | `O(n)` | [Notes](continuation-2181-2190.md) |
| [2191. Sort the Jumbled Numbers](https://leetcode.com/problems/sort-the-jumbled-numbers/) | `O(nD+n log n)` | `O(n)` | [Notes](continuation-2191-2200.md) |
| [2192. All Ancestors of a Node in a Directed Acyclic Graph](https://leetcode.com/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph/) | `O((n+m)ceil(n/w)+A ceil(n/w))` | `O(n+m+n²/w)` | [Notes](continuation-2191-2200.md) |
| [2193. Minimum Number of Moves to Make Palindrome](https://leetcode.com/problems/minimum-number-of-moves-to-make-palindrome/) | `O(n²)` | `O(n)` | [Notes](continuation-2191-2200.md) |
| [2194. Cells in a Range on an Excel Sheet](https://leetcode.com/problems/cells-in-a-range-on-an-excel-sheet/) | `O(CR)` | `O(1)` | [Notes](continuation-2191-2200.md) |
| [2195. Append K Integers With Minimal Sum](https://leetcode.com/problems/append-k-integers-with-minimal-sum/) | `O(n log n)` | `O(n)` | [Notes](continuation-2191-2200.md) |
| [2196. Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions/) | `O(n)` | `O(n)` | [Notes](continuation-2191-2200.md) |
| [2197. Replace Non-Coprime Numbers in Array](https://leetcode.com/problems/replace-non-coprime-numbers-in-array/) | `O(n log M)` | `O(1)` | [Notes](continuation-2191-2200.md) |
| [2200. Find All K-Distant Indices in an Array](https://leetcode.com/problems/find-all-k-distant-indices-in-an-array/) | `O(n)` | `O(1)` | [Notes](continuation-2191-2200.md) |

## 2201-2300

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2201. Count Artifacts That Can Be Extracted](https://leetcode.com/problems/count-artifacts-that-can-be-extracted/) | `O(D+A)` | `O(D)` | [Notes](continuation-2201-2210.md) |
| [2202. Maximize the Topmost Element After K Moves](https://leetcode.com/problems/maximize-the-topmost-element-after-k-moves/) | `O(min(n,k))` | `O(1)` | [Notes](continuation-2201-2210.md) |
| [2203. Minimum Weighted Subgraph With the Required Paths](https://leetcode.com/problems/minimum-weighted-subgraph-with-the-required-paths/) | `O((n+m) log(n+m))` | `O(n+m)` | [Notes](continuation-2201-2210.md) |
| [2206. Divide Array Into Equal Pairs](https://leetcode.com/problems/divide-array-into-equal-pairs/) | `O(n)` | `O(U)` | [Notes](continuation-2201-2210.md) |
| [2207. Maximize Number of Subsequences in a String](https://leetcode.com/problems/maximize-number-of-subsequences-in-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-2201-2210.md) |
| [2208. Minimum Operations to Halve Array Sum](https://leetcode.com/problems/minimum-operations-to-halve-array-sum/) | `O(n log n)` | `O(n)` | [Notes](continuation-2201-2210.md) |
| [2209. Minimum White Tiles After Covering With Carpets](https://leetcode.com/problems/minimum-white-tiles-after-covering-with-carpets/) | `O(nc)` | `O(n)` | [Notes](continuation-2201-2210.md) |
| [2210. Count Hills and Valleys in an Array](https://leetcode.com/problems/count-hills-and-valleys-in-an-array/) | `O(n)` | `O(1)` | [Notes](continuation-2201-2210.md) |
| [2211. Count Collisions on a Road](https://leetcode.com/problems/count-collisions-on-a-road/) | `O(n)` | `O(1)` | [Notes](continuation-2211-2220.md) |
| [2212. Maximum Points in an Archery Competition](https://leetcode.com/problems/maximum-points-in-an-archery-competition/) | `O(R 2^R)` | `O(R)` | [Notes](continuation-2211-2220.md) |
| [2213. Longest Substring of One Repeating Character](https://leetcode.com/problems/longest-substring-of-one-repeating-character/) | `O(n+q log n)` | `O(n)` | [Notes](continuation-2211-2220.md) |
| [2215. Find the Difference of Two Arrays](https://leetcode.com/problems/find-the-difference-of-two-arrays/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2211-2220.md) |
| [2216. Minimum Deletions to Make Array Beautiful](https://leetcode.com/problems/minimum-deletions-to-make-array-beautiful/) | `O(n)` | `O(1)` | [Notes](continuation-2211-2220.md) |
| [2217. Find Palindrome With Fixed Length](https://leetcode.com/problems/find-palindrome-with-fixed-length/) | `O(qd)` | `O(d)` | [Notes](continuation-2211-2220.md) |
| [2218. Maximum Value of K Coins From Piles](https://leetcode.com/problems/maximum-value-of-k-coins-from-piles/) | `O(kC)` | `O(k)` | [Notes](continuation-2211-2220.md) |
| [2220. Minimum Bit Flips to Convert Number](https://leetcode.com/problems/minimum-bit-flips-to-convert-number/) | `O(log M)` | `O(1)` | [Notes](continuation-2211-2220.md) |
| [2221. Find Triangular Sum of an Array](https://leetcode.com/problems/find-triangular-sum-of-an-array/) | `O(n²)` | `O(n)` | [Notes](continuation-2221-2230.md) |
| [2222. Number of Ways to Select Buildings](https://leetcode.com/problems/number-of-ways-to-select-buildings/) | `O(n)` | `O(1)` | [Notes](continuation-2221-2230.md) |
| [2223. Sum of Scores of Built Strings](https://leetcode.com/problems/sum-of-scores-of-built-strings/) | `O(n)` | `O(n)` | [Notes](continuation-2221-2230.md) |
| [2224. Minimum Number of Operations to Convert Time](https://leetcode.com/problems/minimum-number-of-operations-to-convert-time/) | `O(1)` | `O(1)` | [Notes](continuation-2221-2230.md) |
| [2225. Find Players With Zero or One Losses](https://leetcode.com/problems/find-players-with-zero-or-one-losses/) | `O(m+U log U)` | `O(U)` | [Notes](continuation-2221-2230.md) |
| [2226. Maximum Candies Allocated to K Children](https://leetcode.com/problems/maximum-candies-allocated-to-k-children/) | `O(n log M)` | `O(1)` | [Notes](continuation-2221-2230.md) |
| [2227. Encrypt and Decrypt Strings](https://leetcode.com/problems/encrypt-and-decrypt-strings/) | `O(C) build; O(L) per query` | `O(C)` | [Notes](continuation-2221-2230.md) |
| [2231. Largest Number After Digit Swaps by Parity](https://leetcode.com/problems/largest-number-after-digit-swaps-by-parity/) | `O(d log d)` | `O(d)` | [Notes](continuation-2231-2240.md) |
| [2232. Minimize Result by Adding Parentheses to Expression](https://leetcode.com/problems/minimize-result-by-adding-parentheses-to-expression/) | `O(LR(L+R))` | `O(L+R)` | [Notes](continuation-2231-2240.md) |
| [2233. Maximum Product After K Increments](https://leetcode.com/problems/maximum-product-after-k-increments/) | `O(n+k log n)` | `O(n)` | [Notes](continuation-2231-2240.md) |
| [2234. Maximum Total Beauty of the Gardens](https://leetcode.com/problems/maximum-total-beauty-of-the-gardens/) | `O(n log n)` | `O(n)` | [Notes](continuation-2231-2240.md) |
| [2235. Add Two Integers](https://leetcode.com/problems/add-two-integers/) | `O(1)` | `O(1)` | [Notes](continuation-2231-2240.md) |
| [2236. Root Equals Sum of Children](https://leetcode.com/problems/root-equals-sum-of-children/) | `O(1)` | `O(1)` | [Notes](continuation-2231-2240.md) |
| [2239. Find Closest Number to Zero](https://leetcode.com/problems/find-closest-number-to-zero/) | `O(n)` | `O(1)` | [Notes](continuation-2231-2240.md) |
| [2240. Number of Ways to Buy Pens and Pencils](https://leetcode.com/problems/number-of-ways-to-buy-pens-and-pencils/) | `O(total/max(cost1,cost2)+1)` | `O(1)` | [Notes](continuation-2231-2240.md) |
| [2241. Design an ATM Machine](https://leetcode.com/problems/design-an-atm-machine/) | `O(1) per operation` | `O(1)` | [Notes](continuation-2241-2250.md) |
| [2242. Maximum Score of a Node Sequence](https://leetcode.com/problems/maximum-score-of-a-node-sequence/) | `O(n+m)` | `O(n)` | [Notes](continuation-2241-2250.md) |
| [2243. Calculate Digit Sum of a String](https://leetcode.com/problems/calculate-digit-sum-of-a-string/) | `O(n)` | `O(n)` | [Notes](continuation-2241-2250.md) |
| [2244. Minimum Rounds to Complete All Tasks](https://leetcode.com/problems/minimum-rounds-to-complete-all-tasks/) | `O(n)` | `O(U)` | [Notes](continuation-2241-2250.md) |
| [2245. Maximum Trailing Zeros in a Cornered Path](https://leetcode.com/problems/maximum-trailing-zeros-in-a-cornered-path/) | `O(mn log M)` | `O(mn)` | [Notes](continuation-2241-2250.md) |
| [2246. Longest Path With Different Adjacent Characters](https://leetcode.com/problems/longest-path-with-different-adjacent-characters/) | `O(n)` | `O(n)` | [Notes](continuation-2241-2250.md) |
| [2248. Intersection of Multiple Arrays](https://leetcode.com/problems/intersection-of-multiple-arrays/) | `O(N+U log U)` | `O(U)` | [Notes](continuation-2241-2250.md) |
| [2249. Count Lattice Points Inside a Circle](https://leetcode.com/problems/count-lattice-points-inside-a-circle/) | `O(sum(r²))` | `O(U)` | [Notes](continuation-2241-2250.md) |
| [2250. Count Number of Rectangles Containing Each Point](https://leetcode.com/problems/count-number-of-rectangles-containing-each-point/) | `O(n log n + qH log(n+1))` | `O(n+H)` | [Notes](continuation-2241-2250.md) |
| [2251. Number of Flowers in Full Bloom](https://leetcode.com/problems/number-of-flowers-in-full-bloom/) | `O(n log n+q log n)` | `O(n)` | [Notes](continuation-2251-2260.md) |
| [2255. Count Prefixes of a Given String](https://leetcode.com/problems/count-prefixes-of-a-given-string/) | `O(total characters)` | `O(1)` | [Notes](continuation-2251-2260.md) |
| [2256. Minimum Average Difference](https://leetcode.com/problems/minimum-average-difference/) | `O(n)` | `O(1)` | [Notes](continuation-2251-2260.md) |
| [2257. Count Unguarded Cells in the Grid](https://leetcode.com/problems/count-unguarded-cells-in-the-grid/) | `O(mn)` | `O(mn)` | [Notes](continuation-2251-2260.md) |
| [2258. Escape the Spreading Fire](https://leetcode.com/problems/escape-the-spreading-fire/) | `O(mn log(mn))` | `O(mn)` | [Notes](continuation-2251-2260.md) |
| [2259. Remove Digit From Number to Maximize Result](https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/) | `O(n)` | `O(n)` | [Notes](continuation-2251-2260.md) |
| [2260. Minimum Consecutive Cards to Pick Up](https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/) | `O(n)` | `O(U)` | [Notes](continuation-2251-2260.md) |
| [2261. K Divisible Elements Subarrays](https://leetcode.com/problems/k-divisible-elements-subarrays/) | `O(n²)` | `O(n²)` | [Notes](continuation-2261-2270.md) |
| [2262. Total Appeal of A String](https://leetcode.com/problems/total-appeal-of-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-2261-2270.md) |
| [2264. Largest 3-Same-Digit Number in String](https://leetcode.com/problems/largest-3-same-digit-number-in-string/) | `O(n)` | `O(1)` | [Notes](continuation-2261-2270.md) |
| [2265. Count Nodes Equal to Average of Subtree](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/) | `O(n)` | `O(n)` | [Notes](continuation-2261-2270.md) |
| [2266. Count Number of Texts](https://leetcode.com/problems/count-number-of-texts/) | `O(n)` | `O(n)` | [Notes](continuation-2261-2270.md) |
| [2267. Check if There Is a Valid Parentheses String Path](https://leetcode.com/problems/check-if-there-is-a-valid-parentheses-string-path/) | `O(mn ceil((m+n)/w))` | `O(n ceil((m+n)/w))` | [Notes](continuation-2261-2270.md) |
| [2269. Find the K-Beauty of a Number](https://leetcode.com/problems/find-the-k-beauty-of-a-number/) | `O(dk)` | `O(d+k)` | [Notes](continuation-2261-2270.md) |
| [2270. Number of Ways to Split Array](https://leetcode.com/problems/number-of-ways-to-split-array/) | `O(n)` | `O(1)` | [Notes](continuation-2261-2270.md) |
| [2271. Maximum White Tiles Covered by a Carpet](https://leetcode.com/problems/maximum-white-tiles-covered-by-a-carpet/) | `O(n log n)` | `O(n)` | [Notes](continuation-2271-2280.md) |
| [2272. Substring With Largest Variance](https://leetcode.com/problems/substring-with-largest-variance/) | `O(nU²)` | `O(U)` | [Notes](continuation-2271-2280.md) |
| [2273. Find Resultant Array After Removing Anagrams](https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/) | `O(total word sorting)` | `O(max word length)` | [Notes](continuation-2271-2280.md) |
| [2274. Maximum Consecutive Floors Without Special Floors](https://leetcode.com/problems/maximum-consecutive-floors-without-special-floors/) | `O(n log n)` | `O(n)` | [Notes](continuation-2271-2280.md) |
| [2275. Largest Combination With Bitwise AND Greater Than Zero](https://leetcode.com/problems/largest-combination-with-bitwise-and-greater-than-zero/) | `O(n log M)` | `O(1)` | [Notes](continuation-2271-2280.md) |
| [2276. Count Integers in Intervals](https://leetcode.com/problems/count-integers-in-intervals/) | `O(log U) per add; O(1) per count` | `O(q log U)` | [Notes](continuation-2271-2280.md) |
| [2278. Percentage of Letter in String](https://leetcode.com/problems/percentage-of-letter-in-string/) | `O(n)` | `O(1)` | [Notes](continuation-2271-2280.md) |
| [2279. Maximum Bags With Full Capacity of Rocks](https://leetcode.com/problems/maximum-bags-with-full-capacity-of-rocks/) | `O(n log n)` | `O(n)` | [Notes](continuation-2271-2280.md) |
| [2280. Minimum Lines to Represent a Line Chart](https://leetcode.com/problems/minimum-lines-to-represent-a-line-chart/) | `O(n log n)` | `O(n)` | [Notes](continuation-2271-2280.md) |
| [2281. Sum of Total Strength of Wizards](https://leetcode.com/problems/sum-of-total-strength-of-wizards/) | `O(n)` | `O(n)` | [Notes](continuation-2281-2290.md) |
| [2283. Check if Number Has Equal Digit Count and Digit Value](https://leetcode.com/problems/check-if-number-has-equal-digit-count-and-digit-value/) | `O(n)` | `O(1)` | [Notes](continuation-2281-2290.md) |
| [2284. Sender With Largest Word Count](https://leetcode.com/problems/sender-with-largest-word-count/) | `O(C)` | `O(U)` | [Notes](continuation-2281-2290.md) |
| [2285. Maximum Total Importance of Roads](https://leetcode.com/problems/maximum-total-importance-of-roads/) | `O(n log n+m)` | `O(n)` | [Notes](continuation-2281-2290.md) |
| [2286. Booking Concert Tickets in Groups](https://leetcode.com/problems/booking-concert-tickets-in-groups/) | `O(log n) gather; O((n+q) log n) across q scatter calls` | `O(n)` | [Notes](continuation-2281-2290.md) |
| [2287. Rearrange Characters to Make Target String](https://leetcode.com/problems/rearrange-characters-to-make-target-string/) | `O(n+m)` | `O(1)` | [Notes](continuation-2281-2290.md) |
| [2288. Apply Discount to Prices](https://leetcode.com/problems/apply-discount-to-prices/) | `O(n)` | `O(n)` | [Notes](continuation-2281-2290.md) |
| [2289. Steps to Make Array Non-decreasing](https://leetcode.com/problems/steps-to-make-array-non-decreasing/) | `O(n)` | `O(n)` | [Notes](continuation-2281-2290.md) |
| [2290. Minimum Obstacle Removal to Reach Corner](https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner/) | `O(mn)` | `O(mn)` | [Notes](continuation-2281-2290.md) |
| [2293. Min Max Game](https://leetcode.com/problems/min-max-game/) | `O(n)` | `O(n)` | [Notes](continuation-2291-2300.md) |
| [2294. Partition Array Such That Maximum Difference Is K](https://leetcode.com/problems/partition-array-such-that-maximum-difference-is-k/) | `O(n log n)` | `O(n)` | [Notes](continuation-2291-2300.md) |
| [2295. Replace Elements in an Array](https://leetcode.com/problems/replace-elements-in-an-array/) | `O(n+m)` | `O(n)` | [Notes](continuation-2291-2300.md) |
| [2296. Design a Text Editor](https://leetcode.com/problems/design-a-text-editor/) | `O(k) per operation` | `O(n)` | [Notes](continuation-2291-2300.md) |
| [2299. Strong Password Checker II](https://leetcode.com/problems/strong-password-checker-ii/) | `O(n)` | `O(1)` | [Notes](continuation-2291-2300.md) |
| [2300. Successful Pairs of Spells and Potions](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/) | `O(m log m+n log m)` | `O(m)` | [Notes](continuation-2291-2300.md) |

## 2301-2400

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2301. Match Substring After Replacement](https://leetcode.com/problems/match-substring-after-replacement/) | `O((n+mA)ceil(m/w)+R)` | `O(A ceil(m/w)+R)` | [Notes](continuation-2301-2310.md) |
| [2302. Count Subarrays With Score Less Than K](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/) | `O(n)` | `O(1)` | [Notes](continuation-2301-2310.md) |
| [2303. Calculate Amount Paid in Taxes](https://leetcode.com/problems/calculate-amount-paid-in-taxes/) | `O(n)` | `O(1)` | [Notes](continuation-2301-2310.md) |
| [2304. Minimum Path Cost in a Grid](https://leetcode.com/problems/minimum-path-cost-in-a-grid/) | `O(mn²)` | `O(n)` | [Notes](continuation-2301-2310.md) |
| [2305. Fair Distribution of Cookies](https://leetcode.com/problems/fair-distribution-of-cookies/) | `O(k^n)` | `O(n+k)` | [Notes](continuation-2301-2310.md) |
| [2306. Naming a Company](https://leetcode.com/problems/naming-a-company/) | `O(C+26n)` | `O(C)` | [Notes](continuation-2301-2310.md) |
| [2309. Greatest English Letter in Upper and Lower Case](https://leetcode.com/problems/greatest-english-letter-in-upper-and-lower-case/) | `O(n)` | `O(1)` | [Notes](continuation-2301-2310.md) |
| [2310. Sum of Numbers With Units Digit K](https://leetcode.com/problems/sum-of-numbers-with-units-digit-k/) | `O(1)` | `O(1)` | [Notes](continuation-2301-2310.md) |
| [2311. Longest Binary Subsequence Less Than or Equal to K](https://leetcode.com/problems/longest-binary-subsequence-less-than-or-equal-to-k/) | `O(n)` | `O(1)` | [Notes](continuation-2311-2320.md) |
| [2312. Selling Pieces of Wood](https://leetcode.com/problems/selling-pieces-of-wood/) | `O(mn(m+n)+p)` | `O(mn)` | [Notes](continuation-2311-2320.md) |
| [2315. Count Asterisks](https://leetcode.com/problems/count-asterisks/) | `O(n)` | `O(1)` | [Notes](continuation-2311-2320.md) |
| [2316. Count Unreachable Pairs of Nodes in an Undirected Graph](https://leetcode.com/problems/count-unreachable-pairs-of-nodes-in-an-undirected-graph/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2311-2320.md) |
| [2317. Maximum XOR After Operations](https://leetcode.com/problems/maximum-xor-after-operations/) | `O(n)` | `O(1)` | [Notes](continuation-2311-2320.md) |
| [2318. Number of Distinct Roll Sequences](https://leetcode.com/problems/number-of-distinct-roll-sequences/) | `O(n)` | `O(1)` | [Notes](continuation-2311-2320.md) |
| [2319. Check if Matrix Is X-Matrix](https://leetcode.com/problems/check-if-matrix-is-x-matrix/) | `O(n²)` | `O(1)` | [Notes](continuation-2311-2320.md) |
| [2320. Count Number of Ways to Place Houses](https://leetcode.com/problems/count-number-of-ways-to-place-houses/) | `O(n)` | `O(1)` | [Notes](continuation-2311-2320.md) |
| [2321. Maximum Score Of Spliced Array](https://leetcode.com/problems/maximum-score-of-spliced-array/) | `O(n)` | `O(1)` | [Notes](continuation-2321-2330.md) |
| [2322. Minimum Score After Removals on a Tree](https://leetcode.com/problems/minimum-score-after-removals-on-a-tree/) | `O(n²)` | `O(n)` | [Notes](continuation-2321-2330.md) |
| [2325. Decode the Message](https://leetcode.com/problems/decode-the-message/) | `O(n+m)` | `O(len(message)) for joining characters` | [Notes](continuation-2321-2330.md) |
| [2326. Spiral Matrix IV](https://leetcode.com/problems/spiral-matrix-iv/) | `O(mn)` | `O(1)` | [Notes](continuation-2321-2330.md) |
| [2327. Number of People Aware of a Secret](https://leetcode.com/problems/number-of-people-aware-of-a-secret/) | `O(n)` | `O(n)` | [Notes](continuation-2321-2330.md) |
| [2328. Number of Increasing Paths in a Grid](https://leetcode.com/problems/number-of-increasing-paths-in-a-grid/) | `O(mn log(mn))` | `O(mn)` | [Notes](continuation-2321-2330.md) |
| [2331. Evaluate Boolean Binary Tree](https://leetcode.com/problems/evaluate-boolean-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-2331-2340.md) |
| [2332. The Latest Time to Catch a Bus](https://leetcode.com/problems/the-latest-time-to-catch-a-bus/) | `O(b log b+p log p)` | `O(b+p)` | [Notes](continuation-2331-2340.md) |
| [2333. Minimum Sum of Squared Difference](https://leetcode.com/problems/minimum-sum-of-squared-difference/) | `O(n log n)` | `O(n)` | [Notes](continuation-2331-2340.md) |
| [2334. Subarray With Elements Greater Than Varying Threshold](https://leetcode.com/problems/subarray-with-elements-greater-than-varying-threshold/) | `O(n)` | `O(n)` | [Notes](continuation-2331-2340.md) |
| [2335. Minimum Amount of Time to Fill Cups](https://leetcode.com/problems/minimum-amount-of-time-to-fill-cups/) | `O(1)` | `O(1)` | [Notes](continuation-2331-2340.md) |
| [2336. Smallest Number in Infinite Set](https://leetcode.com/problems/smallest-number-in-infinite-set/) | `O(log q) per operation` | `O(q)` | [Notes](continuation-2331-2340.md) |
| [2337. Move Pieces to Obtain a String](https://leetcode.com/problems/move-pieces-to-obtain-a-string/) | `O(n)` | `O(1)` | [Notes](continuation-2331-2340.md) |
| [2338. Count the Number of Ideal Arrays](https://leetcode.com/problems/count-the-number-of-ideal-arrays/) | `O(M log M)` | `O(M)` | [Notes](continuation-2331-2340.md) |
| [2341. Maximum Number of Pairs in Array](https://leetcode.com/problems/maximum-number-of-pairs-in-array/) | `O(n)` | `O(U)` | [Notes](continuation-2341-2350.md) |
| [2342. Max Sum of a Pair With Equal Sum of Digits](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/) | `O(nD)` | `O(U)` | [Notes](continuation-2341-2350.md) |
| [2343. Query Kth Smallest Trimmed Number](https://leetcode.com/problems/query-kth-smallest-trimmed-number/) | `O(nD+q log q)` | `O(n+q)` | [Notes](continuation-2341-2350.md) |
| [2344. Minimum Deletions to Make Array Divisible](https://leetcode.com/problems/minimum-deletions-to-make-array-divisible/) | `O(n log n+m log M)` | `O(n)` | [Notes](continuation-2341-2350.md) |
| [2347. Best Poker Hand](https://leetcode.com/problems/best-poker-hand/) | `O(1)` | `O(1)` | [Notes](continuation-2341-2350.md) |
| [2348. Number of Zero-Filled Subarrays](https://leetcode.com/problems/number-of-zero-filled-subarrays/) | `O(n)` | `O(1)` | [Notes](continuation-2341-2350.md) |
| [2349. Design a Number Container System](https://leetcode.com/problems/design-a-number-container-system/) | `O(log q) amortized per operation` | `O(q)` | [Notes](continuation-2341-2350.md) |
| [2350. Shortest Impossible Sequence of Rolls](https://leetcode.com/problems/shortest-impossible-sequence-of-rolls/) | `O(n)` | `O(k)` | [Notes](continuation-2341-2350.md) |
| [2351. First Letter to Appear Twice](https://leetcode.com/problems/first-letter-to-appear-twice/) | `O(n)` | `O(1)` | [Notes](continuation-2351-2360.md) |
| [2352. Equal Row and Column Pairs](https://leetcode.com/problems/equal-row-and-column-pairs/) | `O(n²)` | `O(n²)` | [Notes](continuation-2351-2360.md) |
| [2353. Design a Food Rating System](https://leetcode.com/problems/design-a-food-rating-system/) | `O(log q) amortized per operation` | `O(n+q)` | [Notes](continuation-2351-2360.md) |
| [2354. Number of Excellent Pairs](https://leetcode.com/problems/number-of-excellent-pairs/) | `O(n+B²)` | `O(n+B)` | [Notes](continuation-2351-2360.md) |
| [2357. Make Array Zero by Subtracting Equal Amounts](https://leetcode.com/problems/make-array-zero-by-subtracting-equal-amounts/) | `O(n)` | `O(U)` | [Notes](continuation-2351-2360.md) |
| [2358. Maximum Number of Groups Entering a Competition](https://leetcode.com/problems/maximum-number-of-groups-entering-a-competition/) | `O(1)` | `O(1)` | [Notes](continuation-2351-2360.md) |
| [2359. Find Closest Node to Given Two Nodes](https://leetcode.com/problems/find-closest-node-to-given-two-nodes/) | `O(n)` | `O(n)` | [Notes](continuation-2351-2360.md) |
| [2360. Longest Cycle in a Graph](https://leetcode.com/problems/longest-cycle-in-a-graph/) | `O(n)` | `O(n)` | [Notes](continuation-2351-2360.md) |
| [2363. Merge Similar Items](https://leetcode.com/problems/merge-similar-items/) | `O(n+m+U log U)` | `O(U)` | [Notes](continuation-2361-2370.md) |
| [2364. Count Number of Bad Pairs](https://leetcode.com/problems/count-number-of-bad-pairs/) | `O(n)` | `O(n)` | [Notes](continuation-2361-2370.md) |
| [2365. Task Scheduler II](https://leetcode.com/problems/task-scheduler-ii/) | `O(n)` | `O(U)` | [Notes](continuation-2361-2370.md) |
| [2366. Minimum Replacements to Sort the Array](https://leetcode.com/problems/minimum-replacements-to-sort-the-array/) | `O(n)` | `O(1)` | [Notes](continuation-2361-2370.md) |
| [2367. Number of Arithmetic Triplets](https://leetcode.com/problems/number-of-arithmetic-triplets/) | `O(n)` | `O(n)` | [Notes](continuation-2361-2370.md) |
| [2368. Reachable Nodes With Restrictions](https://leetcode.com/problems/reachable-nodes-with-restrictions/) | `O(n+m)` | `O(n+m)` | [Notes](continuation-2361-2370.md) |
| [2369. Check if There is a Valid Partition For The Array](https://leetcode.com/problems/check-if-there-is-a-valid-partition-for-the-array/) | `O(n)` | `O(n)` | [Notes](continuation-2361-2370.md) |
| [2370. Longest Ideal Subsequence](https://leetcode.com/problems/longest-ideal-subsequence/) | `O(n(k+1))` | `O(1)` | [Notes](continuation-2361-2370.md) |
| [2373. Largest Local Values in a Matrix](https://leetcode.com/problems/largest-local-values-in-a-matrix/) | `O(n²)` | `O(1)` | [Notes](continuation-2371-2380.md) |
| [2374. Node With Highest Edge Score](https://leetcode.com/problems/node-with-highest-edge-score/) | `O(n)` | `O(n)` | [Notes](continuation-2371-2380.md) |
| [2375. Construct Smallest Number From DI String](https://leetcode.com/problems/construct-smallest-number-from-di-string/) | `O(n)` | `O(n)` | [Notes](continuation-2371-2380.md) |
| [2376. Count Special Integers](https://leetcode.com/problems/count-special-integers/) | `O(D*2^10*10)` | `O(D*2^10)` | [Notes](continuation-2371-2380.md) |
| [2379. Minimum Recolors to Get K Consecutive Black Blocks](https://leetcode.com/problems/minimum-recolors-to-get-k-consecutive-black-blocks/) | `O(n)` | `O(1)` | [Notes](continuation-2371-2380.md) |
| [2380. Time Needed to Rearrange a Binary String](https://leetcode.com/problems/time-needed-to-rearrange-a-binary-string/) | `O(n)` | `O(1)` | [Notes](continuation-2371-2380.md) |
| [2381. Shifting Letters II](https://leetcode.com/problems/shifting-letters-ii/) | `O(n+q)` | `O(n)` | [Notes](continuation-2381-2390.md) |
| [2382. Maximum Segment Sum After Removals](https://leetcode.com/problems/maximum-segment-sum-after-removals/) | `O(n alpha(n))` | `O(n)` | [Notes](continuation-2381-2390.md) |
| [2383. Minimum Hours of Training to Win a Competition](https://leetcode.com/problems/minimum-hours-of-training-to-win-a-competition/) | `O(n)` | `O(1)` | [Notes](continuation-2381-2390.md) |
| [2384. Largest Palindromic Number](https://leetcode.com/problems/largest-palindromic-number/) | `O(n)` | `O(n)` | [Notes](continuation-2381-2390.md) |
| [2385. Amount of Time for Binary Tree to Be Infected](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/) | `O(n)` | `O(n)` | [Notes](continuation-2381-2390.md) |
| [2386. Find the K-Sum of an Array](https://leetcode.com/problems/find-the-k-sum-of-an-array/) | `O(n log n+k log k)` | `O(n+k)` | [Notes](continuation-2381-2390.md) |
| [2389. Longest Subsequence With Limited Sum](https://leetcode.com/problems/longest-subsequence-with-limited-sum/) | `O(n log n+q log n)` | `O(n)` | [Notes](continuation-2381-2390.md) |
| [2390. Removing Stars From a String](https://leetcode.com/problems/removing-stars-from-a-string/) | `O(n)` | `O(n)` | [Notes](continuation-2381-2390.md) |
| [2391. Minimum Amount of Time to Collect Garbage](https://leetcode.com/problems/minimum-amount-of-time-to-collect-garbage/) | `O(n+C)` | `O(1)` | [Notes](continuation-2391-2400.md) |
| [2392. Build a Matrix With Conditions](https://leetcode.com/problems/build-a-matrix-with-conditions/) | `O(k²+r+c)` | `O(k+r+c)` | [Notes](continuation-2391-2400.md) |
| [2395. Find Subarrays With Equal Sum](https://leetcode.com/problems/find-subarrays-with-equal-sum/) | `O(n)` | `O(n)` | [Notes](continuation-2391-2400.md) |
| [2396. Strictly Palindromic Number](https://leetcode.com/problems/strictly-palindromic-number/) | `O(1)` | `O(1)` | [Notes](continuation-2391-2400.md) |
| [2397. Maximum Rows Covered by Columns](https://leetcode.com/problems/maximum-rows-covered-by-columns/) | `O(mn+(m+k) C(n,k))` | `O(m+k)` | [Notes](continuation-2391-2400.md) |
| [2398. Maximum Number of Robots Within Budget](https://leetcode.com/problems/maximum-number-of-robots-within-budget/) | `O(n)` | `O(n)` | [Notes](continuation-2391-2400.md) |
| [2399. Check Distances Between Same Letters](https://leetcode.com/problems/check-distances-between-same-letters/) | `O(n)` | `O(1)` | [Notes](continuation-2391-2400.md) |
| [2400. Number of Ways to Reach a Position After Exactly k Steps](https://leetcode.com/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/) | `O(k) arithmetic operations` | `O(1) auxiliary variables` | [Notes](continuation-2391-2400.md) |

## 2401-2500

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2401. Longest Nice Subarray](https://leetcode.com/problems/longest-nice-subarray/) | `O(n)` | `O(1)` | [Notes](continuation-2401-2410.md) |
| [2402. Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii/) | `O(m log m + (n+m) log n)` | `O(n+m)` | [Notes](continuation-2401-2410.md) |
| [2404. Most Frequent Even Element](https://leetcode.com/problems/most-frequent-even-element/) | `O(n)` | `O(U)` | [Notes](continuation-2401-2410.md) |
| [2405. Optimal Partition of String](https://leetcode.com/problems/optimal-partition-of-string/) | `O(n)` | `O(1)` | [Notes](continuation-2401-2410.md) |
| [2406. Divide Intervals Into Minimum Number of Groups](https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/) | `O(n log n)` | `O(n)` | [Notes](continuation-2401-2410.md) |
| [2407. Longest Increasing Subsequence II](https://leetcode.com/problems/longest-increasing-subsequence-ii/) | `O(M+n log M)` | `O(M)` | [Notes](continuation-2401-2410.md) |
| [2408. Design SQL](https://leetcode.com/problems/design-sql/) | `O(c) insertion; O(1) lookup/removal; O(total output) export` | `O(rows and cells)` | [Notes](continuation-2401-2410.md) |
| [2409. Count Days Spent Together](https://leetcode.com/problems/count-days-spent-together/) | `O(1)` | `O(1)` | [Notes](continuation-2401-2410.md) |
| [2410. Maximum Matching of Players With Trainers](https://leetcode.com/problems/maximum-matching-of-players-with-trainers/) | `O(n log n+m log m)` | `O(n+m)` | [Notes](continuation-2401-2410.md) |
| [2411. Smallest Subarrays With Maximum Bitwise OR](https://leetcode.com/problems/smallest-subarrays-with-maximum-bitwise-or/) | `O(nB)` | `O(B)` | [Notes](continuation-2411-2420.md) |
| [2412. Minimum Money Required Before Transactions](https://leetcode.com/problems/minimum-money-required-before-transactions/) | `O(n)` | `O(1)` | [Notes](continuation-2411-2420.md) |
| [2413. Smallest Even Multiple](https://leetcode.com/problems/smallest-even-multiple/) | `O(1)` | `O(1)` | [Notes](continuation-2411-2420.md) |
| [2414. Length of the Longest Alphabetical Continuous Substring](https://leetcode.com/problems/length-of-the-longest-alphabetical-continuous-substring/) | `O(n)` | `O(1)` | [Notes](continuation-2411-2420.md) |
| [2415. Reverse Odd Levels of Binary Tree](https://leetcode.com/problems/reverse-odd-levels-of-binary-tree/) | `O(n)` | `O(h)` | [Notes](continuation-2411-2420.md) |
| [2416. Sum of Prefix Scores of Strings](https://leetcode.com/problems/sum-of-prefix-scores-of-strings/) | `O(nD log n)` | `O(n)` | [Notes](continuation-2411-2420.md) |
| [2418. Sort the People](https://leetcode.com/problems/sort-the-people/) | `O(n log n)` | `O(n)` | [Notes](continuation-2411-2420.md) |
| [2419. Longest Subarray With Maximum Bitwise AND](https://leetcode.com/problems/longest-subarray-with-maximum-bitwise-and/) | `O(n)` | `O(1)` | [Notes](continuation-2411-2420.md) |
| [2420. Find All Good Indices](https://leetcode.com/problems/find-all-good-indices/) | `O(n)` | `O(n)` | [Notes](continuation-2411-2420.md) |
| [2421. Number of Good Paths](https://leetcode.com/problems/number-of-good-paths/) | `O(n log n)` | `O(n)` | [Notes](continuation-2421-2430.md) |
| [2423. Remove Letter To Equalize Frequency](https://leetcode.com/problems/remove-letter-to-equalize-frequency/) | `O(n+U²)` | `O(U)` | [Notes](continuation-2421-2430.md) |
| [2424. Longest Uploaded Prefix](https://leetcode.com/problems/longest-uploaded-prefix/) | `O(1) amortized per upload; O(1) query` | `O(n)` | [Notes](continuation-2421-2430.md) |
| [2425. Bitwise XOR of All Pairings](https://leetcode.com/problems/bitwise-xor-of-all-pairings/) | `O(n+m)` | `O(1)` | [Notes](continuation-2421-2430.md) |
| [2426. Number of Pairs Satisfying Inequality](https://leetcode.com/problems/number-of-pairs-satisfying-inequality/) | `O(n log n)` | `O(n)` | [Notes](continuation-2421-2430.md) |
| [2427. Number of Common Factors](https://leetcode.com/problems/number-of-common-factors/) | `O(sqrt(gcd(a,b)))` | `O(1)` | [Notes](continuation-2421-2430.md) |
| [2428. Maximum Sum of an Hourglass](https://leetcode.com/problems/maximum-sum-of-an-hourglass/) | `O(mn)` | `O(1)` | [Notes](continuation-2421-2430.md) |
| [2429. Minimize XOR](https://leetcode.com/problems/minimize-xor/) | `O(B)` | `O(1)` | [Notes](continuation-2421-2430.md) |
| [2430. Maximum Deletions on a String](https://leetcode.com/problems/maximum-deletions-on-a-string/) | `O(n²)` | `O(n)` | [Notes](continuation-2421-2430.md) |
| [2432. The Employee That Worked on the Longest Task](https://leetcode.com/problems/the-employee-that-worked-on-the-longest-task/) | `O(n)` | `O(1)` | [Notes](continuation-2431-2440.md) |
| [2433. Find The Original Array of Prefix Xor](https://leetcode.com/problems/find-the-original-array-of-prefix-xor/) | `O(n)` | `O(1) excluding output` | [Notes](continuation-2431-2440.md) |
| [2434. Using a Robot to Print the Lexicographically Smallest String](https://leetcode.com/problems/using-a-robot-to-print-the-lexicographically-smallest-string/) | `O(n)` | `O(n)` | [Notes](continuation-2431-2440.md) |
| [2435. Paths in Matrix Whose Sum Is Divisible by K](https://leetcode.com/problems/paths-in-matrix-whose-sum-is-divisible-by-k/) | `O(mnk)` | `O(nk)` | [Notes](continuation-2431-2440.md) |
| [2437. Number of Valid Clock Times](https://leetcode.com/problems/number-of-valid-clock-times/) | `O(1)` | `O(1)` | [Notes](continuation-2431-2440.md) |
| [2438. Range Product Queries of Powers](https://leetcode.com/problems/range-product-queries-of-powers/) | `O(log² n + q)` | `O(log² n) excluding output` | [Notes](continuation-2431-2440.md) |
| [2439. Minimize Maximum of Array](https://leetcode.com/problems/minimize-maximum-of-array/) | `O(n)` | `O(1)` | [Notes](continuation-2431-2440.md) |
| [2440. Create Components With Same Value](https://leetcode.com/problems/create-components-with-same-value/) | `O(n d + sqrt(S)) for d candidate divisors of total S` | `O(n + d)` | [Notes](continuation-2431-2440.md) |
| [2441. Largest Positive Integer That Exists With Its Negative](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/) | `O(n)` | `O(n)` | [Notes](continuation-2441-2450.md) |
| [2442. Count Number of Distinct Integers After Reverse Operations](https://leetcode.com/problems/count-number-of-distinct-integers-after-reverse-operations/) | `O(n log M)` | `O(n)` | [Notes](continuation-2441-2450.md) |
| [2443. Sum of Number and Its Reverse](https://leetcode.com/problems/sum-of-number-and-its-reverse/) | `O(n log n)` | `O(log n)` | [Notes](continuation-2441-2450.md) |
| [2444. Count Subarrays With Fixed Bounds](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/) | `O(n)` | `O(1)` | [Notes](continuation-2441-2450.md) |
| [2446. Determine if Two Events Have Conflict](https://leetcode.com/problems/determine-if-two-events-have-conflict/) | `O(1)` | `O(1)` | [Notes](continuation-2441-2450.md) |
| [2447. Number of Subarrays With GCD Equal to K](https://leetcode.com/problems/number-of-subarrays-with-gcd-equal-to-k/) | `O(n log² M)` | `O(log M)` | [Notes](continuation-2441-2450.md) |
| [2448. Minimum Cost to Make Array Equal](https://leetcode.com/problems/minimum-cost-to-make-array-equal/) | `O(n log n)` | `O(n)` | [Notes](continuation-2441-2450.md) |
| [2449. Minimum Number of Operations to Make Arrays Similar](https://leetcode.com/problems/minimum-number-of-operations-to-make-arrays-similar/) | `O(n log n)` | `O(n)` | [Notes](continuation-2441-2450.md) |
| [2451. Odd String Difference](https://leetcode.com/problems/odd-string-difference/) | `O(nm)` | `O(n + m)` | [Notes](continuation-2451-2460.md) |
| [2452. Words Within Two Edits of Dictionary](https://leetcode.com/problems/words-within-two-edits-of-dictionary/) | `O(qdm)` | `O(1) excluding output` | [Notes](continuation-2451-2460.md) |
| [2453. Destroy Sequential Targets](https://leetcode.com/problems/destroy-sequential-targets/) | `O(n)` | `O(n)` | [Notes](continuation-2451-2460.md) |
| [2454. Next Greater Element IV](https://leetcode.com/problems/next-greater-element-iv/) | `O(n)` | `O(n)` | [Notes](continuation-2451-2460.md) |
| [2455. Average Value of Even Numbers That Are Divisible by Three](https://leetcode.com/problems/average-value-of-even-numbers-that-are-divisible-by-three/) | `O(n)` | `O(1)` | [Notes](continuation-2451-2460.md) |
| [2456. Most Popular Video Creator](https://leetcode.com/problems/most-popular-video-creator/) | `O(n)` | `O(n)` | [Notes](continuation-2451-2460.md) |
| [2457. Minimum Addition to Make Integer Beautiful](https://leetcode.com/problems/minimum-addition-to-make-integer-beautiful/) | `O(log² n)` | `O(log n)` | [Notes](continuation-2451-2460.md) |
| [2458. Height of Binary Tree After Subtree Removal Queries](https://leetcode.com/problems/height-of-binary-tree-after-subtree-removal-queries/) | `O(n + q)` | `O(n) excluding output` | [Notes](continuation-2451-2460.md) |
| [2460. Apply Operations to an Array](https://leetcode.com/problems/apply-operations-to-an-array/) | `O(n)` | `O(1)` | [Notes](continuation-2451-2460.md) |
| [2461. Maximum Sum of Distinct Subarrays With Length K](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/) | `O(n)` | `O(k)` | [Notes](continuation-2461-2470.md) |
| [2462. Total Cost to Hire K Workers](https://leetcode.com/problems/total-cost-to-hire-k-workers/) | `O(c + k log(c + 1))` | `O(c)` | [Notes](continuation-2461-2470.md) |
| [2463. Minimum Total Distance Traveled](https://leetcode.com/problems/minimum-total-distance-traveled/) | `O(fr² + f log f + r log r)` | `O(f + r)` | [Notes](continuation-2461-2470.md) |
| [2465. Number of Distinct Averages](https://leetcode.com/problems/number-of-distinct-averages/) | `O(n log n)` | `O(n)` | [Notes](continuation-2461-2470.md) |
| [2466. Count Ways To Build Good Strings](https://leetcode.com/problems/count-ways-to-build-good-strings/) | `O(high)` | `O(high)` | [Notes](continuation-2461-2470.md) |
| [2467. Most Profitable Path in a Tree](https://leetcode.com/problems/most-profitable-path-in-a-tree/) | `O(n)` | `O(n)` | [Notes](continuation-2461-2470.md) |
| [2468. Split Message Based on Limit](https://leetcode.com/problems/split-message-based-on-limit/) | `O(n log n)` | `O(1) excluding output` | [Notes](continuation-2461-2470.md) |
| [2469. Convert the Temperature](https://leetcode.com/problems/convert-the-temperature/) | `O(1)` | `O(1)` | [Notes](continuation-2461-2470.md) |
| [2470. Number of Subarrays With LCM Equal to K](https://leetcode.com/problems/number-of-subarrays-with-lcm-equal-to-k/) | `O(n log² k)` | `O(log k)` | [Notes](continuation-2461-2470.md) |
| [2471. Minimum Number of Operations to Sort a Binary Tree by Level](https://leetcode.com/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/) | `O(n log n)` | `O(n)` | [Notes](continuation-2471-2480.md) |
| [2472. Maximum Number of Non-overlapping Palindrome Substrings](https://leetcode.com/problems/maximum-number-of-non-overlapping-palindrome-substrings/) | `O(nk)` | `O(k)` | [Notes](continuation-2471-2480.md) |
| [2475. Number of Unequal Triplets in Array](https://leetcode.com/problems/number-of-unequal-triplets-in-array/) | `O(n)` | `O(n)` | [Notes](continuation-2471-2480.md) |
| [2476. Closest Nodes Queries in a Binary Search Tree](https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree/) | `O(n + q log n)` | `O(n)` | [Notes](continuation-2471-2480.md) |
| [2477. Minimum Fuel Cost to Report to the Capital](https://leetcode.com/problems/minimum-fuel-cost-to-report-to-the-capital/) | `O(n)` | `O(n)` | [Notes](continuation-2471-2480.md) |
| [2478. Number of Beautiful Partitions](https://leetcode.com/problems/number-of-beautiful-partitions/) | `O(kn)` | `O(n)` | [Notes](continuation-2471-2480.md) |
| [2481. Minimum Cuts to Divide a Circle](https://leetcode.com/problems/minimum-cuts-to-divide-a-circle/) | `O(1)` | `O(1)` | [Notes](continuation-2481-2490.md) |
| [2482. Difference Between Ones and Zeros in Row and Column](https://leetcode.com/problems/difference-between-ones-and-zeros-in-row-and-column/) | `O(mn)` | `O(m + n) excluding output` | [Notes](continuation-2481-2490.md) |
| [2483. Minimum Penalty for a Shop](https://leetcode.com/problems/minimum-penalty-for-a-shop/) | `O(n)` | `O(1)` | [Notes](continuation-2481-2490.md) |
| [2484. Count Palindromic Subsequences](https://leetcode.com/problems/count-palindromic-subsequences/) | `O(100n)` | `O(100)` | [Notes](continuation-2481-2490.md) |
| [2485. Find the Pivot Integer](https://leetcode.com/problems/find-the-pivot-integer/) | `O(log n)` | `O(1)` | [Notes](continuation-2481-2490.md) |
| [2486. Append Characters to String to Make Subsequence](https://leetcode.com/problems/append-characters-to-string-to-make-subsequence/) | `O(len(s))` | `O(1)` | [Notes](continuation-2481-2490.md) |
| [2487. Remove Nodes From Linked List](https://leetcode.com/problems/remove-nodes-from-linked-list/) | `O(n)` | `O(1)` | [Notes](continuation-2481-2490.md) |
| [2488. Count Subarrays With Median K](https://leetcode.com/problems/count-subarrays-with-median-k/) | `O(n)` | `O(n)` | [Notes](continuation-2481-2490.md) |
| [2490. Circular Sentence](https://leetcode.com/problems/circular-sentence/) | `O(n)` | `O(1)` | [Notes](continuation-2481-2490.md) |
| [2491. Divide Players Into Teams of Equal Skill](https://leetcode.com/problems/divide-players-into-teams-of-equal-skill/) | `O(n log n)` | `O(n)` | [Notes](continuation-2491-2500.md) |
| [2492. Minimum Score of a Path Between Two Cities](https://leetcode.com/problems/minimum-score-of-a-path-between-two-cities/) | `O(n + m)` | `O(n + m)` | [Notes](continuation-2491-2500.md) |
| [2493. Divide Nodes Into the Maximum Number of Groups](https://leetcode.com/problems/divide-nodes-into-the-maximum-number-of-groups/) | `O(n(n + m))` | `O(n + m)` | [Notes](continuation-2491-2500.md) |
| [2496. Maximum Value of a String in an Array](https://leetcode.com/problems/maximum-value-of-a-string-in-an-array/) | `O(total characters)` | `O(1)` | [Notes](continuation-2491-2500.md) |
| [2497. Maximum Star Sum of a Graph](https://leetcode.com/problems/maximum-star-sum-of-a-graph/) | `O(n + m log(m + 1))` | `O(n + m)` | [Notes](continuation-2491-2500.md) |
| [2498. Frog Jump II](https://leetcode.com/problems/frog-jump-ii/) | `O(n)` | `O(1)` | [Notes](continuation-2491-2500.md) |
| [2499. Minimum Total Cost to Make Arrays Unequal](https://leetcode.com/problems/minimum-total-cost-to-make-arrays-unequal/) | `O(n)` | `O(n)` | [Notes](continuation-2491-2500.md) |
| [2500. Delete Greatest Value in Each Row](https://leetcode.com/problems/delete-greatest-value-in-each-row/) | `O(mn log(n + 1))` | `O(mn)` | [Notes](continuation-2491-2500.md) |

## 2501-2600

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2501. Longest Square Streak in an Array](https://leetcode.com/problems/longest-square-streak-in-an-array/) | `O(n + u log u)` | `O(u)` | [Notes](continuation-2501-2510.md) |
| [2502. Design Memory Allocator](https://leetcode.com/problems/design-memory-allocator/) | `O(n) per operation` | `O(n)` | [Notes](continuation-2501-2510.md) |
| [2503. Maximum Number of Points From Grid Queries](https://leetcode.com/problems/maximum-number-of-points-from-grid-queries/) | `O(mn log(mn) + q log q)` | `O(mn + q)` | [Notes](continuation-2501-2510.md) |
| [2506. Count Pairs Of Similar Strings](https://leetcode.com/problems/count-pairs-of-similar-strings/) | `O(total characters)` | `O(n) for a fixed alphabet` | [Notes](continuation-2501-2510.md) |
| [2507. Smallest Value After Replacing With Sum of Prime Factors](https://leetcode.com/problems/smallest-value-after-replacing-with-sum-of-prime-factors/) | `O(sqrt(n) log n)` | `O(1)` | [Notes](continuation-2501-2510.md) |
| [2508. Add Edges to Make Degrees of All Nodes Even](https://leetcode.com/problems/add-edges-to-make-degrees-of-all-nodes-even/) | `O(n + m)` | `O(n + m)` | [Notes](continuation-2501-2510.md) |
| [2509. Cycle Length Queries in a Tree](https://leetcode.com/problems/cycle-length-queries-in-a-tree/) | `O(qn)` | `O(1) excluding output` | [Notes](continuation-2501-2510.md) |
| [2511. Maximum Enemy Forts That Can Be Captured](https://leetcode.com/problems/maximum-enemy-forts-that-can-be-captured/) | `O(n)` | `O(1)` | [Notes](continuation-2511-2520.md) |
| [2512. Reward Top K Students](https://leetcode.com/problems/reward-top-k-students/) | `O(L + n log n)` | `O(L + n)` | [Notes](continuation-2511-2520.md) |
| [2513. Minimize the Maximum of Two Arrays](https://leetcode.com/problems/minimize-the-maximum-of-two-arrays/) | `O(log(c1 + c2))` | `O(1)` | [Notes](continuation-2511-2520.md) |
| [2514. Count Anagrams](https://leetcode.com/problems/count-anagrams/) | `O(n + log mod)` | `O(n)` | [Notes](continuation-2511-2520.md) |
| [2515. Shortest Distance to Target String in a Circular Array](https://leetcode.com/problems/shortest-distance-to-target-string-in-a-circular-array/) | `O(nm)` | `O(1)` | [Notes](continuation-2511-2520.md) |
| [2516. Take K of Each Character From Left and Right](https://leetcode.com/problems/take-k-of-each-character-from-left-and-right/) | `O(n)` | `O(1)` | [Notes](continuation-2511-2520.md) |
| [2517. Maximum Tastiness of Candy Basket](https://leetcode.com/problems/maximum-tastiness-of-candy-basket/) | `O(n log n + n log M)` | `O(n)` | [Notes](continuation-2511-2520.md) |
| [2518. Number of Great Partitions](https://leetcode.com/problems/number-of-great-partitions/) | `O(nk)` | `O(k)` | [Notes](continuation-2511-2520.md) |
| [2520. Count the Digits That Divide a Number](https://leetcode.com/problems/count-the-digits-that-divide-a-number/) | `O(log n)` | `O(log n)` | [Notes](continuation-2511-2520.md) |
| [2521. Distinct Prime Factors of Product of Array](https://leetcode.com/problems/distinct-prime-factors-of-product-of-array/) | `O(n + u sqrt(M))` | `O(u + p)` | [Notes](continuation-2521-2530.md) |
| [2522. Partition String Into Substrings With Values at Most K](https://leetcode.com/problems/partition-string-into-substrings-with-values-at-most-k/) | `O(n)` | `O(1)` | [Notes](continuation-2521-2530.md) |
| [2523. Closest Prime Numbers in Range](https://leetcode.com/problems/closest-prime-numbers-in-range/) | `O(R log log R)` | `O(R)` | [Notes](continuation-2521-2530.md) |
| [2525. Categorize Box According to Criteria](https://leetcode.com/problems/categorize-box-according-to-criteria/) | `O(1)` | `O(1)` | [Notes](continuation-2521-2530.md) |
| [2526. Find Consecutive Integers from a Data Stream](https://leetcode.com/problems/find-consecutive-integers-from-a-data-stream/) | `O(1) per call` | `O(1)` | [Notes](continuation-2521-2530.md) |
| [2527. Find Xor-Beauty of Array](https://leetcode.com/problems/find-xor-beauty-of-array/) | `O(n)` | `O(1)` | [Notes](continuation-2521-2530.md) |
| [2528. Maximize the Minimum Powered City](https://leetcode.com/problems/maximize-the-minimum-powered-city/) | `O(n log(k + 2))` | `O(n)` | [Notes](continuation-2521-2530.md) |
| [2529. Maximum Count of Positive Integer and Negative Integer](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/) | `O(n)` | `O(1)` | [Notes](continuation-2521-2530.md) |
| [2530. Maximal Score After Applying K Operations](https://leetcode.com/problems/maximal-score-after-applying-k-operations/) | `O((n + k) log(n + 1))` | `O(n)` | [Notes](continuation-2521-2530.md) |
| [2531. Make Number of Distinct Characters Equal](https://leetcode.com/problems/make-number-of-distinct-characters-equal/) | `O(n + m + A²)` | `O(A)` | [Notes](continuation-2531-2540.md) |
| [2532. Time to Cross a Bridge](https://leetcode.com/problems/time-to-cross-a-bridge/) | `O((n + k) log(k + 1))` | `O(k)` | [Notes](continuation-2531-2540.md) |

## 2601-2700

| Problem | Time | Space | Batch |
| --- | --- | --- | --- |
| [2610. Convert an Array Into a 2D Array With Conditions](https://leetcode.com/problems/convert-an-array-into-a-2d-array-with-conditions/) | `O(n) expected` | `O(u)` | [Notes](legacy-2601-2700.md) |
