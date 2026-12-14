from typing import List


class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        n, m = len(nums1), len(nums2)
        dp = [[0]*(m+1) for _ in range(n+1)]
        for t in range(1, k+1):
            nxt = [[-10**18]*(m+1) for _ in range(n+1)]
            for i in range(t, n+1):
                for j in range(t, m+1):
                    take = dp[i-1][j-1]+nums1[i-1]*nums2[j-1]
                    nxt[i][j] = max(take, nxt[i-1][j], nxt[i][j-1])
            dp = nxt
        return dp[n][m]
