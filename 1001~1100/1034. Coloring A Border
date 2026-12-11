from typing import List


class Solution:
    def colorBorder(self, grid: List[List[int]], row: int, col: int, color: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        original = grid[row][col]
        seen = {(row, col)}
        stack = [(row, col)]
        border = []
        while stack:
            r, c = stack.pop()
            boundary = False
            for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
                x, y = r+dr, c+dc
                if not (0 <= x < m and 0 <= y < n) or grid[x][y] != original:
                    boundary = True
                elif (x, y) not in seen:
                    seen.add((x, y))
                    stack.append((x, y))
            if boundary:
                border.append((r, c))
        for r, c in border:
            grid[r][c] = color
        return grid
