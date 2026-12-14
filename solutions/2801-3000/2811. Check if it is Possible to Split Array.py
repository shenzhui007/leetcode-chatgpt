from typing import List


class Solution:
    def canSplitArray(self, nums: List[int], m: int) -> bool:
        return len(nums) <= 2 or any(nums[i - 1] + nums[i] >= m for i in range(1, len(nums)))
