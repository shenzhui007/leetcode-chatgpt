from typing import List


class Solution:
    def minRemovals(self, nums: List[int], target: int) -> int:
        dp = {0: 0}
        for x in nums:
            target ^= x
            for y, cost in dp.copy().items():
                z = x ^ y
                dp[z] = min(dp.get(z, 41), cost+1)
        return dp.get(target, -1)
