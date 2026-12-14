from typing import List


class Solution:
    def findIndices(self, nums: List[int], indexDifference: int,
                    valueDifference: int) -> List[int]:
        low = high = 0
        for j in range(indexDifference, len(nums)):
            i = j - indexDifference
            if nums[i] < nums[low]:
                low = i
            if nums[i] > nums[high]:
                high = i
            if nums[j] - nums[low] >= valueDifference:
                return [low, j]
            if nums[high] - nums[j] >= valueDifference:
                return [high, j]
        return [-1, -1]
