from typing import List


class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        increasing = decreasing = True
        for i in range(1, len(nums)):
            a, b = nums[i - 1], nums[i]
            if a < b:
                decreasing = False
            elif a > b:
                increasing = False
            if not increasing and not decreasing:
                return False
        return True
