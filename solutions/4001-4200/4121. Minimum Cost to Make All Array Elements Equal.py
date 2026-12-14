from typing import List


class Solution:
    def minCost(self, nums: List[int]) -> int:
        n = len(nums)
        best = float("inf")
        start = 0
        for i, x in enumerate(nums):
            if i and x != nums[i - 1]:
                start = i
            if i > 0 and start < n - 1:
                best = min(best, (n - i + start - 1) * x)
        return best
