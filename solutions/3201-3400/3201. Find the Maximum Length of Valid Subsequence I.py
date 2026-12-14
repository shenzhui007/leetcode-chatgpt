from typing import List


class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        k = 2
        dp = [[0] * k for _ in range(k)]
        for x in nums:
            a = x % k
            for b in range(k):
                dp[a][b] = dp[b][a] + 1
        return max(map(max, dp))
