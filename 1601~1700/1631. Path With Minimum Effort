from heapq import heappop, heappush
from typing import List

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])
        best = [[float('inf')] * cols for _ in heights]
        best[0][0] = 0
        heap = [(0, 0, 0)]
        while heap:
            effort, r, c = heappop(heap)
            if effort != best[r][c]:
                continue
            if (r, c) == (rows - 1, cols - 1):
                return effort
            for a, b in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= a < rows and 0 <= b < cols:
                    candidate = max(effort, abs(heights[r][c] - heights[a][b]))
                    if candidate < best[a][b]:
                        best[a][b] = candidate
                        heappush(heap, (candidate, a, b))
        return 0
