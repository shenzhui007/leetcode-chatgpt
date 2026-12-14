from math import isqrt
from typing import List


class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0
        for base in range(1, n + 1):
            # Any two indices of the form base * j² multiply to a square.
            total = sum(nums[base * j * j - 1] for j in range(1, isqrt(n // base) + 1))
            best = max(best, total)
        return best
