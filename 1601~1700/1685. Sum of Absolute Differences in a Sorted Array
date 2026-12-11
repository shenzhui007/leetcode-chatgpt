from typing import List

class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        left = 0
        right = sum(nums)
        result = []
        for i, value in enumerate(nums):
            right -= value
            result.append(value * i - left + right - value * (len(nums) - 1 - i))
            left += value
        return result
