from typing import List


class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        start = nums.index(min(nums))
        for i in range(len(nums)):
            if i != start and nums[i] < nums[i - 1]:
                return -1
        return (-start) % len(nums)
