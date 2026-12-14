from typing import List


class Solution:
    def maxScore(self, a: List[int], b: List[int]) -> int:
        dp = [0] + [float("-inf")] * 4
        for x in b:
            for i in range(3, -1, -1):
                dp[i + 1] = max(dp[i + 1], dp[i] + a[i] * x)
        return dp[4]
