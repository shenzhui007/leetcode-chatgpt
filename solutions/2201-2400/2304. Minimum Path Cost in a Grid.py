from typing import List

class Solution:
    def minPathCost(self, grid: List[List[int]], moveCost: List[List[int]]) -> int:
        previous = grid[0][:]
        for row in range(1, len(grid)):
            source_values = grid[row - 1]
            current = []
            for col, value in enumerate(grid[row]):
                best = min(cost + moveCost[source][col]
                           for cost, source in zip(previous, source_values))
                current.append(value + best)
            previous = current
        return min(previous)
