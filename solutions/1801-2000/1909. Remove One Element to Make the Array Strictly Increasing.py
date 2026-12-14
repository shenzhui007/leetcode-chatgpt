from typing import List

class Solution:
    def canBeIncreasing(self, nums: List[int]) -> bool:
        def valid(skip):
            previous = float('-inf')
            for i, value in enumerate(nums):
                if i == skip:
                    continue
                if value <= previous:
                    return False
                previous = value
            return True
        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                return valid(i) or valid(i - 1)
        return True
