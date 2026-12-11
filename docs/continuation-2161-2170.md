# Continuation 2161–2170

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [2161. Partition Array According to Given Pivot](https://leetcode.com/problems/partition-array-according-to-given-pivot/) | Medium | Stably collect the three comparison groups | O(n) | O(n) |
| [2162. Minimum Cost to Set Cooking Time](https://leetcode.com/problems/minimum-cost-to-set-cooking-time/) | Medium | Try the two valid minute-second encodings and simulate entry costs | O(1) | O(1) |
| [2163. Minimum Difference in Sums After Removal of Elements](https://leetcode.com/problems/minimum-difference-in-sums-after-removal-of-elements/) | Hard | Use heaps for minimum prefix and maximum suffix sums of n elements | O(n log n) | O(n) |
| [2164. Sort Even and Odd Indices Independently](https://leetcode.com/problems/sort-even-and-odd-indices-independently/) | Easy | Sort even-indexed values ascending and odd-indexed values descending | O(n log n) | O(n) |
| [2165. Smallest Value of the Rearranged Number](https://leetcode.com/problems/smallest-value-of-the-rearranged-number/) | Medium | Sort digits by sign and move the first nonzero digit to the front if needed | O(d log d) | O(d) |
| [2166. Design Bitset](https://leetcode.com/problems/design-bitset/) | Medium | Store raw bits, a global inversion flag and the current number of ones | O(1) per update or count; O(n) to serialize | O(n) |
| [2167. Minimum Time to Remove All Cars Containing Illegal Goods](https://leetcode.com/problems/minimum-time-to-remove-all-cars-containing-illegal-goods/) | Hard | Combine a rolling prefix deletion cost with suffix deletion at each split | O(n) | O(1) |
| [2169. Count Operations to Obtain Zero](https://leetcode.com/problems/count-operations-to-obtain-zero/) | Easy | Batch repeated subtraction using Euclidean division | O(log(max(a,b)+1)) | O(1) |
| [2170. Minimum Operations to Make the Array Alternating](https://leetcode.com/problems/minimum-operations-to-make-the-array-alternating/) | Medium | Choose distinct values from the two most frequent candidates per parity | O(n) | O(n) |

- [2168](https://leetcode.com/problems/unique-substrings-with-equal-digit-frequency/) requires Premium.

LeetCode accepted all nine Python3 solutions across 1475 test cases.
