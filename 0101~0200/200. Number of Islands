from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        m, n = len(grid), len(grid[0])
        islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    islands += 1
                    self.dfs(grid, i, j)
        return islands

    def dfs(self, grid: List[List[str]], i: int, j: int) -> None:
        rows, cols = len(grid), len(grid[0])
        grid[i][j] = '0'
        stack = [(i, j)]
        while stack:
            row, col = stack.pop()
            for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                if 0 <= r < rows and 0 <= c < cols and grid[r][c] == '1':
                    grid[r][c] = '0'
                    stack.append((r, c))
