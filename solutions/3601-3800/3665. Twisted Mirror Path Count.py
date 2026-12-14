from typing import List


class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        mod = 1000000007
        down = [0]*len(grid[0])
        down[0] = 1
        for row in grid:
            right = 0
            for j, mirror in enumerate(row):
                if mirror:
                    right, down[j] = down[j], right
                else:
                    right = down[j] = (right+down[j])%mod
        return down[-1]
