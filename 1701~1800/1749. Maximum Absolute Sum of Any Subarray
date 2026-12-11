from typing import List

class Solution:
    def maxAbsoluteSum(self, nums: List[int]) -> int:
        low = high = prefix = 0
        for value in nums:
            prefix += value
            low = min(low, prefix)
            high = max(high, prefix)
        return high - low
