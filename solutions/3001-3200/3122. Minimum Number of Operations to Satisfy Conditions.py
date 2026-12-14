from typing import List


class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        cost = [0] * 10
        for j in range(len(grid[0])):
            counts = [0] * 10
            for row in grid:
                counts[row[j]] += 1
            first, second = sorted(cost)[:2]
            cost = [len(grid) - counts[d] + (second if cost[d] == first else first)
                    for d in range(10)]
        return min(cost)
