from typing import List


class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        return max(abs(x - nums[i-1]) for i, x in enumerate(nums))
