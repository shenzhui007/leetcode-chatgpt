from heapq import heappop, heappush
from typing import List

class Solution:
    def maxPoints(self, grid: List[List[int]], queries: List[int]) -> List[int]:
        rows, cols = len(grid), len(grid[0])
        frontier = [(grid[0][0], 0, 0)]
        seen = [bytearray(cols) for _ in range(rows)]
        seen[0][0] = 1
        answer = [0] * len(queries)
        points = 0
        for index in sorted(range(len(queries)), key=queries.__getitem__):
            threshold = queries[index]
            while frontier and frontier[0][0] < threshold:
                _, row, col = heappop(frontier)
                points += 1
                for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                    if 0 <= r < rows and 0 <= c < cols and not seen[r][c]:
                        seen[r][c] = 1
                        heappush(frontier, (grid[r][c], r, c))
            answer[index] = points
        return answer
