from typing import List


class Solution:
    def findScore(self, nums: List[int]) -> int:
        score = 0
        start = 0
        while start < len(nums):
            end = start
            while end + 1 < len(nums) and nums[end] > nums[end + 1]:
                end += 1
            # The local minimum wins ties on its right and marks that neighbor.
            for i in range(end, start - 1, -2):
                score += nums[i]
            start = end + 2
        return score
