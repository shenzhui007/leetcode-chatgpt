from functools import cache
from math import gcd
from typing import List

class Solution:
    def maxScore(self, nums: List[int]) -> int:
        size = len(nums)
        values = [[gcd(a, b) for b in nums] for a in nums]

        @cache
        def dp(mask):
            if mask == (1 << size) - 1:
                return 0
            operation = mask.bit_count() // 2 + 1
            best = 0
            for i in range(size):
                if mask >> i & 1:
                    continue
                for j in range(i + 1, size):
                    if not mask >> j & 1:
                        next_mask = mask | (1 << i) | (1 << j)
                        best = max(best, operation * values[i][j] + dp(next_mask))
            return best

        return dp(0)
