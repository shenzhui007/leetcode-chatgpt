from typing import List


class Solution:
    def maxStrength(self, nums: List[int]) -> int:
        low = high = nums[0]
        for i in range(1, len(nums)):
            x = nums[i]
            products = (low, high, x, low * x, high * x)
            low, high = min(products), max(products)
        return high
