# Historical backfill: 689–721

| Problem | Difficulty | Approach | Time | Auxiliary space |
| --- | --- | --- | --- | --- |
| [689. Maximum Sum of 3 Non-Overlapping Subarrays](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/) | Hard | Prefix sums and best left/right windows | O(n) | O(n) |
| [691. Stickers to Spell Word](https://leetcode.com/problems/stickers-to-spell-word/) | Hard | Memoized search over remaining letter counts | Exponential in target length | State cache |
| [697. Degree of an Array](https://leetcode.com/problems/degree-of-an-array/) | Easy | Counts and first/last occurrence | O(n) | O(n) |
| [698. Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | Medium | Memoized bitmask with current bucket progress | O(n 2^n) | O(2^n) |
| [706. Design HashMap](https://leetcode.com/problems/design-hashmap/) | Easy | Separate chaining with independent buckets | O(1) expected per operation | O(n+B) |
| [710. Random Pick with Blacklist](https://leetcode.com/problems/random-pick-with-blacklist/) | Hard | Map blocked small values to allowed tail values | O(b) setup, O(1) pick | O(b) |
| [715. Range Module](https://leetcode.com/problems/range-module/) | Hard | Sorted endpoints with parity and binary search | O(n) update, O(log n) query | O(n) |
| [721. Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | Union email components then sort | O(E log E) | O(E) |

**Online verification:** all eight Accepted (615/615 testcases).
