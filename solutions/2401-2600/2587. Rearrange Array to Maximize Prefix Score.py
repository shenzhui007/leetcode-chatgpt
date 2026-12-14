from typing import List


class Solution:
    def maxScore(self, nums: List[int]) -> int:
        total = 0
        for i, x in enumerate(sorted(nums, reverse=True)):
            total += x
            if total <= 0:
                return i
        return len(nums)
