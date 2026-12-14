from typing import List


class Solution:
    def longestArithSeqLength(self, nums: List[int]) -> int:
        dp = [{} for _ in nums]
        best = 2
        for i, value in enumerate(nums):
            for j in range(i):
                diff = value - nums[j]
                length = dp[j].get(diff, 1) + 1
                dp[i][diff] = max(dp[i].get(diff, 0), length)
                best = max(best, dp[i][diff])
        return best
