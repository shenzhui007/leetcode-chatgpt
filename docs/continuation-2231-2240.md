# Continuation 2231–2240

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2231. Largest Number After Digit Swaps by Parity](https://leetcode.com/problems/largest-number-after-digit-swaps-by-parity/) | Easy | Sort each parity class and use its largest digit at the next matching position | O(d log d) | O(d) |
| [2232. Minimize Result by Adding Parentheses to Expression](https://leetcode.com/problems/minimize-result-by-adding-parentheses-to-expression/) | Medium | Enumerate the two cuts and evaluate the resulting product of three terms | O(LR(L+R)) | O(L+R) |
| [2233. Maximum Product After K Increments](https://leetcode.com/problems/maximum-product-after-k-increments/) | Medium | Use a min heap to increment the smallest current entry | O(n+k log n) | O(n) |
| [2234. Maximum Total Beauty of the Gardens](https://leetcode.com/problems/maximum-total-beauty-of-the-gardens/) | Hard | Enumerate completed gardens and binary-search leveling costs for the remaining prefix | O(n log n) | O(n) |
| [2235. Add Two Integers](https://leetcode.com/problems/add-two-integers/) | Easy | Return the integer sum | O(1) | O(1) |
| [2236. Root Equals Sum of Children](https://leetcode.com/problems/root-equals-sum-of-children/) | Easy | Compare the root value with its children’s sum | O(1) | O(1) |
| [2239. Find Closest Number to Zero](https://leetcode.com/problems/find-closest-number-to-zero/) | Easy | Minimize absolute value and prefer the larger number on ties | O(n) | O(1) |
| [2240. Number of Ways to Buy Pens and Pencils](https://leetcode.com/problems/number-of-ways-to-buy-pens-and-pencils/) | Medium | Enumerate counts of the more expensive item and count affordable quantities of the other | O(total/max(cost1,cost2)+1) | O(1) |

- [2237](https://leetcode.com/problems/count-positions-on-street-with-required-brightness/) requires Premium.
- [2238](https://leetcode.com/problems/number-of-times-a-driver-was-a-passenger/) requires Premium.

LeetCode accepted all eight Python3 solutions across 1457 test cases.
