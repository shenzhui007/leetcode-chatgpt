from collections import Counter
from typing import List

class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        counts = Counter()
        total = best = 0
        for i, value in enumerate(nums):
            total += value
            counts[value] += 1
            if i >= k:
                removed = nums[i - k]
                total -= removed
                counts[removed] -= 1
                if not counts[removed]:
                    del counts[removed]
            if len(counts) == k:
                best = max(best, total)
        return best
