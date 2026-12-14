from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        from itertools import accumulate
        p = list(accumulate(cost, initial=0))
        dp = [0]
        for i, x in enumerate(accumulate(nums), 1):
            dp.append(min(dp[j] + x*(p[i]-p[j]) + k*(p[-1]-p[j]) for j in range(i)))
        return dp[-1]
