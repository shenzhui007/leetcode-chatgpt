from typing import List


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        best = 0
        for row in range(rows):
            for col in range(cols):
                if not grid[row][col]:
                    continue
                area = 0
                stack = [(row, col)]
                grid[row][col] = 0
                while stack:
                    r, c = stack.pop()
                    area += 1
                    for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                        if 0 <= i < rows and 0 <= j < cols and grid[i][j]:
                            grid[i][j] = 0
                            stack.append((i, j))
                best = max(best, area)
        return best
