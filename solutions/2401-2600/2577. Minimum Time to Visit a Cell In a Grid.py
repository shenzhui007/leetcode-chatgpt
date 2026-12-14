from heapq import heappop, heappush
from typing import List


class Solution:
    def minimumTime(self, grid: List[List[int]]) -> int:
        if min(grid[0][1], grid[1][0]) > 1:
            return -1
        m, n = len(grid), len(grid[0])
        dist = [[float("inf")] * n for _ in range(m)]
        dist[0][0] = 0
        queue = [(0, 0, 0)]
        while queue:
            time, r, c = heappop(queue)
            if time != dist[r][c]:
                continue
            if r == m - 1 and c == n - 1:
                return time
            for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= i < m and 0 <= j < n:
                    arrival = time + 1
                    gate = grid[i][j]
                    if arrival < gate:
                        # A round trip along an open edge adds two seconds.
                        arrival = gate + (gate - arrival) % 2
                    if arrival < dist[i][j]:
                        dist[i][j] = arrival
                        heappush(queue, (arrival, i, j))
        return -1
