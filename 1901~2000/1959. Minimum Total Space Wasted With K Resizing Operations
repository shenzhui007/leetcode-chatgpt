from typing import List

class Solution:
    def minSpaceWastedKResizing(self, nums: List[int], k: int) -> int:
        n = len(nums)
        waste = [[0] * n for _ in nums]
        for i in range(n):
            maximum = total = 0
            for j in range(i,n):
                maximum = max(maximum,nums[j])
                total += nums[j]
                waste[i][j] = maximum*(j-i+1)-total
        dp = [0]+[float('inf')]*n
        for _ in range(k+1):
            current = [0]+[float('inf')]*n
            for end in range(1,n+1):
                current[end] = min(dp[start]+waste[start][end-1] for start in range(end))
            dp = current
        return dp[n]
