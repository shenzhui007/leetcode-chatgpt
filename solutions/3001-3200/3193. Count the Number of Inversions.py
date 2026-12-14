from typing import List


class Solution:
    def numberOfPermutations(self, n: int, requirements: List[List[int]]) -> int:
        required = dict(requirements)
        limit = required[n - 1]
        dp = [1] + [0] * limit
        for i in range(n):
            nxt = [0] * (limit + 1)
            window = 0
            for j in range(limit + 1):
                window += dp[j]
                if j > i:
                    window -= dp[j - i - 1]
                if i not in required or required[i] == j:
                    nxt[j] = window % 1000000007
            dp = nxt
        return dp[limit]
