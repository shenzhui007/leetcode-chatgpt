from typing import List


class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        seen = set()
        ans = 0
        for i in range(m):
            for j in range(n):
                if not grid[i][j] or (i, j) in seen:
                    continue
                q = [(i, j)]
                seen.add((i, j))
                total = 0
                for x, y in q:
                    total += grid[x][y]
                    for a, b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                        if 0 <= a < m and 0 <= b < n and grid[a][b] and (a,b) not in seen:
                            seen.add((a,b))
                            q.append((a,b))
                ans += total%k == 0
        return ans
