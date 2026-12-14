from typing import List

class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        total = best = nums[0]
        for i in range(1, len(nums)):
            total = total + nums[i] if nums[i] > nums[i - 1] else nums[i]
            best = max(best, total)
        return best
