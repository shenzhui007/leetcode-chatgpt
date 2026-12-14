from typing import List


class Solution:
    def maximumTotalCost(self, nums: List[int]) -> int:
        plus = nums[0]
        minus = float("-inf")
        for i in range(1, len(nums)):
            x = nums[i]
            plus, minus = max(plus, minus) + x, plus - x
        return max(plus, minus)
