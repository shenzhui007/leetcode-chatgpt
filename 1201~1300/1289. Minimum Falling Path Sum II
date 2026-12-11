from typing import List


class Solution:
    def minFallingPathSum(self, grid: List[List[int]]) -> int:
        dp=grid[0][:]
        for row in grid[1:]:
            index=min(range(len(dp)),key=dp.__getitem__)
            first=dp[index]
            second=min(value for j,value in enumerate(dp) if j!=index)
            dp=[value+(second if j==index else first) for j,value in enumerate(row)]
        return min(dp)
