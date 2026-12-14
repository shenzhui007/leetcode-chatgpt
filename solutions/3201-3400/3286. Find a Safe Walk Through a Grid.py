from typing import List


class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        from collections import deque
        m, n = len(grid), len(grid[0])
        dist = [[health] * n for _ in grid]
        dist[0][0] = grid[0][0]
        queue = deque([(0, 0)])
        while queue:
            i, j = queue.popleft()
            for a, b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0 <= a < m and 0 <= b < n:
                    cost = dist[i][j] + grid[a][b]
                    if cost < dist[a][b]:
                        dist[a][b] = cost
                        if grid[a][b]:
                            queue.append((a, b))
                        else:
                            queue.appendleft((a, b))
        return dist[-1][-1] < health
