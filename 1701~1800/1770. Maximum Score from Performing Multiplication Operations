from typing import List

class Solution:
    def maximumScore(self, nums: List[int], multipliers: List[int]) -> int:
        n, m = len(nums), len(multipliers)
        dp = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            multiplier = multipliers[i]
            for left in range(i + 1):
                right = n - 1 - (i - left)
                dp[left] = max(multiplier * nums[left] + dp[left + 1],
                               multiplier * nums[right] + dp[left])
        return dp[0]
