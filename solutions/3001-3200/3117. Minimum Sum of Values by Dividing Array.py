from math import inf
from typing import List


class Solution:
    def minimumValueSum(self, nums: List[int], andValues: List[int]) -> int:
        n = len(nums)
        dp = [0] + [inf] * n
        for target in andValues:
            nxt = [inf] * (n + 1)
            active = {}
            for i, x in enumerate(nums):
                if dp[i] < inf:
                    # An empty segment has all bits set before its first AND.
                    active[-1] = dp[i]
                merged = {}
                for mask, cost in active.items():
                    value = mask & x
                    if value & target == target:
                        merged[value] = min(merged.get(value, inf), cost)
                active = merged
                if target in active:
                    nxt[i + 1] = active[target] + x
            dp = nxt
        return dp[n] if dp[n] < inf else -1
