class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        total = 0.0
        for left, first in enumerate(nums):
            low = high = first
            for right in range(left, len(nums)):
                low = min(low, nums[right])
                high = max(high, nums[right])
                total += high / low
        return total
