from typing import List


class Solution:
    def minFlips(self, grid: List[List[int]]) -> int:
        def cost(rows):
            return sum(sum(a != b for a, b in zip(row, reversed(row))) // 2 for row in rows)
        return min(cost(grid), cost(zip(*grid)))
