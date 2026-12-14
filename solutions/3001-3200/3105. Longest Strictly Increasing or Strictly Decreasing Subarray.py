from typing import List


class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        up = down = best = 1
        for i in range(1, len(nums)):
            up = up + 1 if nums[i] > nums[i - 1] else 1
            down = down + 1 if nums[i] < nums[i - 1] else 1
            best = max(best, up, down)
        return best
