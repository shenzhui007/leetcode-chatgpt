from typing import List

class Solution:
    def minSubsequence(self, nums: List[int]) -> List[int]:
        ordered = sorted(nums, reverse=True)
        total = sum(ordered)
        selected = 0
        for i, value in enumerate(ordered):
            selected += value
            if 2 * selected > total:
                return ordered[:i + 1]
        return []
