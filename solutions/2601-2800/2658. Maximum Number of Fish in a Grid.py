from typing import List


class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = set()
        best = 0
        for i in range(m):
            for j in range(n):
                if not grid[i][j] or (i, j) in visited:
                    continue
                stack = [(i, j)]
                visited.add((i, j))
                total = 0
                while stack:
                    r, c = stack.pop()
                    total += grid[r][c]
                    for x, y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if 0 <= x < m and 0 <= y < n and grid[x][y] and (x, y) not in visited:
                            visited.add((x, y))
                            stack.append((x, y))
                best = max(best, total)
        return best
