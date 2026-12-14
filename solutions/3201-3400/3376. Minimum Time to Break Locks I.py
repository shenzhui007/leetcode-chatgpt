from typing import List


class Solution:
    def findMinimumTime(self, strength: List[int], K: int) -> int:
        from functools import cache

        @cache
        def solve(mask):
            rate = 1 + K * mask.bit_count()
            return min(((x+rate-1)//rate + solve(mask | (1 << i))
                        for i, x in enumerate(strength) if not mask >> i & 1), default=0)

        return solve(0)
