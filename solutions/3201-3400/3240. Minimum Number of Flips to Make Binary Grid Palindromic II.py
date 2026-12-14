from typing import List


class Solution:
    def minFlips(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cost = pairs = diff = 0
        for i in range((m + 1) // 2):
            for j in range((n + 1) // 2):
                rows = {i, m - 1 - i}
                cols = {j, n - 1 - j}
                size = len(rows) * len(cols)
                ones = sum(grid[a][b] for a in rows for b in cols)
                if size == 4:
                    cost += min(ones, 4 - ones)
                elif size == 2:
                    diff += ones == 1
                    pairs += ones == 2
                else:
                    cost += ones
        return cost + (diff if diff else 2 * (pairs % 2))
