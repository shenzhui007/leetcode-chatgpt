from typing import List


class Solution:
    def minXor(self, nums: List[int], k: int) -> int:
        n = len(nums)
        inf = 1 << 31
        dp = [0]+[inf]*n
        for parts in range(1, k+1):
            nxt = [inf]*(n+1)
            for i in range(parts, n+1):
                x = 0
                for j in range(i-1, parts-2, -1):
                    x ^= nums[j]
                    nxt[i] = min(nxt[i], max(dp[j], x))
            dp = nxt
        return dp[n]
