from typing import List


class Solution:
    def matrixSum(self, nums: List[List[int]]) -> int:
        maxima = [0] * len(nums[0])
        for row in nums:
            for i, value in enumerate(sorted(row)):
                maxima[i] = max(maxima[i], value)
        return sum(maxima)
