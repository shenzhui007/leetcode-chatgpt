from typing import List


class Solution:
    def maxIncreaseKeepingSkyline(self, grid: List[List[int]]) -> int:
        rows = [max(row) for row in grid]
        cols = [max(col) for col in zip(*grid)]
        return sum(
            min(rows[r], cols[c]) - height
            for r, row in enumerate(grid)
            for c, height in enumerate(row)
        )
