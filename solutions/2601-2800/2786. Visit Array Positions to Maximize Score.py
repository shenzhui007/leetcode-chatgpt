from math import inf
from typing import List


class Solution:
    def maxScore(self, nums: List[int], x: int) -> int:
        best = [-inf, -inf]
        best[nums[0] % 2] = nums[0]
        for i in range(1, len(nums)):
            value = nums[i]
            p = value % 2
            best[p] = value + max(best[p], best[1 - p] - x)
        return max(best)
