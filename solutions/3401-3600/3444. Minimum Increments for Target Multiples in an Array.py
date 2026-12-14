from typing import List


class Solution:
    def minimumIncrements(self, nums: List[int], target: List[int]) -> int:
        from math import lcm
        size = 1 << len(target)
        mult = [lcm(*(x for i, x in enumerate(target) if mask >> i & 1))
                for mask in range(size)]
        dp = [0] + [float("inf")] * (size-1)
        for x in nums:
            cost = [-x % m for m in mult]
            for mask in range(size-1, 0, -1):
                sub = mask
                while sub:
                    dp[mask] = min(dp[mask], dp[mask^sub] + cost[sub])
                    sub = (sub-1) & mask
        return dp[-1]
