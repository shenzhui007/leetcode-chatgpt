from typing import List


class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cells = {}
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    cells[r, c] = len(cells)
                    if grid[r][c] == 1:
                        start = (r, c)
                    elif grid[r][c] == 2:
                        end = (r, c)

        def visit(r, c, remaining):
            if (r, c) == end:
                return int(remaining == 0)
            answer = 0
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p = (r + dr, c + dc)
                if p in cells:
                    bit = 1 << cells[p]
                    if remaining & bit:
                        answer += visit(*p, remaining ^ bit)
            return answer

        remaining = ((1 << len(cells)) - 1) ^ (1 << cells[start])
        return visit(*start, remaining)
