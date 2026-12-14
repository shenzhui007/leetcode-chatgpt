from typing import List


class Solution:
    def maxDifference(self, nums: List[int]) -> int:
        one = two = 0
        for i in range(len(nums) - 1, -1, -1):
            x = nums[i]
            best = x + (one if x % 3 else -one)
            if i + 1 < len(nums):
                x += nums[i + 1]
                best = max(best, x + (two if x % 3 else -two))
            one, two = best, one
        return one
