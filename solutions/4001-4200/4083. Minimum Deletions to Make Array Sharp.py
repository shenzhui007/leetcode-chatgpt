from typing import List


class Solution:
    def minDeletions(self, nums: List[int]) -> int:
        return sum(a == b for a, b in zip(nums, nums[1:]))
