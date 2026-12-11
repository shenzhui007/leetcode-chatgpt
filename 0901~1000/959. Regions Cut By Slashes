from typing import List


class Solution:
    def regionsBySlashes(self, grid: List[str]) -> int:
        n = 3 * len(grid)
        blocked = [[False] * n for _ in range(n)]
        for r, row in enumerate(grid):
            for c, char in enumerate(row):
                if char == "/":
                    for i in range(3):
                        blocked[3*r + i][3*c + 2 - i] = True
                elif char == "\\":
                    for i in range(3):
                        blocked[3*r + i][3*c + i] = True

        regions = 0
        for r in range(n):
            for c in range(n):
                if blocked[r][c]:
                    continue
                regions += 1
                blocked[r][c] = True
                stack = [(r, c)]
                while stack:
                    x, y = stack.pop()
                    for a, b in ((x-1,y), (x+1,y), (x,y-1), (x,y+1)):
                        if 0 <= a < n and 0 <= b < n and not blocked[a][b]:
                            blocked[a][b] = True
                            stack.append((a, b))
        return regions
