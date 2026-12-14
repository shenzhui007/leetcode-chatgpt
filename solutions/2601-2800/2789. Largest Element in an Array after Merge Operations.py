from typing import List


class Solution:
    def maxArrayValue(self, nums: List[int]) -> int:
        merged = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] <= merged:
                merged += nums[i]
            else:
                merged = nums[i]
        return merged
