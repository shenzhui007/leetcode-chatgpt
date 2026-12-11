from typing import List

class Solution:
    def minDifference(self, nums: List[int]) -> int:
        if len(nums) <= 4:
            return 0
        values = sorted(nums)
        return min(values[len(values) - 4 + i] - values[i] for i in range(4))
