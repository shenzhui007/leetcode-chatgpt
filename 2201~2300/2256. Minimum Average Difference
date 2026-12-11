from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        remaining = sum(nums)
        prefix = best_index = 0
        best = float('inf')
        for i, value in enumerate(nums):
            prefix += value
            remaining -= value
            count = len(nums) - i - 1
            right_average = remaining // count if count else 0
            difference = abs(prefix // (i + 1) - right_average)
            if difference < best:
                best, best_index = difference, i
        return best_index
