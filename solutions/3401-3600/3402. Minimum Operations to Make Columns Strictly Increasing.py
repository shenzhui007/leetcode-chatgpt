from typing import List


class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        ans = 0
        for j in range(len(grid[0])):
            prev = -1
            for row in grid:
                prev = max(prev+1, row[j])
                ans += prev - row[j]
        return ans
