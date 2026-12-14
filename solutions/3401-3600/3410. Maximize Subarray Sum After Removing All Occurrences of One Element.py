from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int]) -> int:
        prefix = low = adjusted = 0
        removed = {}
        best = nums[0]
        for x in nums:
            prefix += x
            best = max(best, prefix - adjusted)
            if x < 0:
                removed[x] = min(low, removed.get(x, 0)) + x
                adjusted = min(adjusted, removed[x])
            low = min(low, prefix)
            adjusted = min(adjusted, low)
        return best
