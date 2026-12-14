from typing import List


class Solution:
    def resultArray(self, nums: List[int], k: int) -> List[int]:
        dp = [0]*k
        ans = dp.copy()
        for x in nums:
            nxt = [0]*k
            nxt[x%k] = 1
            for r, count in enumerate(dp):
                nxt[r*x%k] += count
            dp = nxt
            for r in range(k):
                ans[r] += dp[r]
        return ans
