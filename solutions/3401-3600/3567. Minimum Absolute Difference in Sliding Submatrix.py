from typing import List


class Solution:
    def minAbsDiff(self, grid: List[List[int]], k: int) -> List[List[int]]:
        def window(i, j):
            a = sorted({x for row in grid[i:i+k] for x in row[j:j+k]})
            return min((y-x for x, y in zip(a, a[1:])), default=0)

        return [[window(i, j) for j in range(len(grid[0])-k+1)]
                for i in range(len(grid)-k+1)]
