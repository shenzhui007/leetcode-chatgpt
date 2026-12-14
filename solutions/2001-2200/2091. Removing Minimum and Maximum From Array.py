from typing import List

class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        low, high = sorted((nums.index(min(nums)), nums.index(max(nums))))
        length = len(nums)
        return min(high + 1, length - low, low + 1 + length - high)
