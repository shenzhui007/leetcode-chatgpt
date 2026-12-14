from typing import List


class Solution:
    def maxSumAfterPartitioning(self, arr: List[int], k: int) -> int:
        dp = [0]*(len(arr)+1)
        for end in range(1,len(dp)):
            largest = 0
            for length in range(1,min(end,k)+1):
                largest = max(largest, arr[end-length])
                dp[end] = max(dp[end], dp[end-length]+length*largest)
        return dp[-1]
