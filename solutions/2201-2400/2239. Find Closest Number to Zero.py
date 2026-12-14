from typing import List

class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        return min(nums, key=lambda value: (abs(value), -value))
