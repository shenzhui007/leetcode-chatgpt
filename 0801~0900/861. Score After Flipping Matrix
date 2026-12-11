from typing import List


class Solution:
    def matrixScore(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        score = 0
        for c in range(n):
            ones = sum(row[c] == row[0] for row in grid)
            score += max(ones, m - ones) * (1 << (n - c - 1))
        return score
