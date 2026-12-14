from typing import List


class Solution:
    def minCost(self, nums: List[int]) -> int:
        even, odd = 0, float("inf")
        for x in nums[1:-1]:
            even, odd = min(even, odd + x), min(odd, even + x)
        return nums[0] + nums[-1] + even
