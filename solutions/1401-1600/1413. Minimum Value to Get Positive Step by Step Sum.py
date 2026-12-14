from typing import List

class Solution:
    def minStartValue(self, nums: List[int]) -> int:
        prefix = lowest = 0
        for value in nums:
            prefix += value
            lowest = min(lowest, prefix)
        return 1 - lowest
