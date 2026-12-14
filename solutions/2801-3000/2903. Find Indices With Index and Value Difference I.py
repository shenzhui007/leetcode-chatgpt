from typing import List


class Solution:
    def findIndices(self, nums: List[int], indexDifference: int,
                    valueDifference: int) -> List[int]:
        for i, value in enumerate(nums):
            for j in range(i + indexDifference, len(nums)):
                if abs(value - nums[j]) >= valueDifference:
                    return [i, j]
        return [-1, -1]
