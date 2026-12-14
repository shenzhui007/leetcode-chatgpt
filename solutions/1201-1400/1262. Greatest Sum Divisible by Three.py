from typing import List


class Solution:
    def maxSumDivThree(self, nums: List[int]) -> int:
        dp=[0,-1,-1]
        for value in nums:
            nxt=dp[:]
            for old in dp:
                if old>=0:
                    total=old+value
                    nxt[total%3]=max(nxt[total%3],total)
            dp=nxt
        return dp[0]
