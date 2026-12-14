from typing import List


class Solution:
    def countSubarrays(self, nums: List[int]) -> int:
        return sum(2*(a+c) == b for a, b, c in zip(nums, nums[1:], nums[2:]))
