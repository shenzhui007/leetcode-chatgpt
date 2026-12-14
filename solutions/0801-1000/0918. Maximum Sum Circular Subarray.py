from typing import List


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        max_end = min_end = max_sum = min_sum = total = nums[0]
        for i in range(1, len(nums)):
            value = nums[i]
            max_end = max(value, max_end + value)
            min_end = min(value, min_end + value)
            max_sum = max(max_sum, max_end)
            min_sum = min(min_sum, min_end)
            total += value
        if max_sum < 0:
            return max_sum
        return max(max_sum, total - min_sum)
