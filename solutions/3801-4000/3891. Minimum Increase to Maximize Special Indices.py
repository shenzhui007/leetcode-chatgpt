from typing import List


class Solution:
    def minIncrease(self, nums: List[int]) -> int:
        a = b = (0, 0)
        for x, y, z in zip(nums, nums[1:], nums[2:]):
            a, b = b, min(b, (a[0]-1, a[1]+max(0, max(x, z)+1-y)))
        return b[1]
