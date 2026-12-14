from typing import List


class Solution:
    def numFactoredBinaryTrees(self, arr: List[int]) -> int:
        mod = 10**9 + 7
        ordered = sorted(arr)
        dp = {}
        for i, root in enumerate(ordered):
            ways = 1
            for left in ordered[:i]:
                if root % left == 0 and root // left in dp:
                    ways += dp[left] * dp[root // left]
            dp[root] = ways % mod
        return sum(dp.values()) % mod
