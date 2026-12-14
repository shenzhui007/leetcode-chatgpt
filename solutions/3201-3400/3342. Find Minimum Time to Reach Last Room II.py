from typing import List


class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        from heapq import heappop, heappush
        m, n = len(moveTime), len(moveTime[0])
        dist = [[float("inf")] * n for _ in range(m)]
        dist[0][0] = 0
        heap = [(0, 0, 0)]
        while heap:
            t, i, j = heappop(heap)
            if t != dist[i][j]:
                continue
            if i == m - 1 and j == n - 1:
                return t
            for x, y in ((i+1,j), (i-1,j), (i,j+1), (i,j-1)):
                if 0 <= x < m and 0 <= y < n:
                    arrival = max(t, moveTime[x][y]) + 1 + (i + j) % 2
                    if arrival < dist[x][y]:
                        dist[x][y] = arrival
                        heappush(heap, (arrival, x, y))
