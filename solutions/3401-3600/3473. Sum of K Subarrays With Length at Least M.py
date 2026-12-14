from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int, m: int) -> int:
        from itertools import accumulate
        p = list(accumulate(nums, initial=0))
        dp = [0]*len(p)
        for _ in range(k):
            row = [float("-inf")]*len(p)
            best = float("-inf")
            for i in range(m, len(p)):
                best = max(best, dp[i-m]-p[i-m])
                row[i] = max(row[i-1], p[i]+best)
            dp = row
        return dp[-1]
