from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        best = run = 2
        for i in range(2, len(nums)):
            run = run+1 if nums[i] == nums[i-1]+nums[i-2] else 2
            best = max(best, run)
        return best
