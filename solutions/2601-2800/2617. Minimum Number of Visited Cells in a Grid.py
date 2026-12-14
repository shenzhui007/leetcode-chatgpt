from heapq import heappop, heappush
from typing import List


class Solution:
    def minimumVisitedCells(self, grid: List[List[int]]) -> int:
        # Each entry is (visited cells, last reachable coordinate).
        columns = [[] for _ in grid[0]]
        for i, values in enumerate(grid):
            row = []
            for j, jump in enumerate(values):
                col = columns[j]
                while row and row[0][1] < j:
                    heappop(row)
                while col and col[0][1] < i:
                    heappop(col)
                cost = 1 if i == j == 0 else float("inf")
                if row:
                    cost = min(cost, row[0][0] + 1)
                if col:
                    cost = min(cost, col[0][0] + 1)
                if jump and cost != float("inf"):
                    heappush(row, (cost, j + jump))
                    heappush(col, (cost, i + jump))
        return cost if cost != float("inf") else -1
