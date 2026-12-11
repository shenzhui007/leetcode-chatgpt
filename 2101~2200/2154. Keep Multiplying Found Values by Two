from typing import List

class Solution:
    def findFinalValue(self, nums: List[int], original: int) -> int:
        available = set(nums)
        while original in available:
            original *= 2
        return original
