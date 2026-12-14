from typing import List

class Solution:
    def sellingWood(self, m: int, n: int, prices: List[List[int]]) -> int:
        revenue = [[0] * (n + 1) for _ in range(m + 1)]
        for height, width, value in prices:
            revenue[height][width] = value

        for height in range(1, m + 1):
            row = revenue[height]
            for width in range(1, n + 1):
                best = row[width]
                for cut in range(1, height // 2 + 1):
                    best = max(best, revenue[cut][width] + revenue[height - cut][width])
                for cut in range(1, width // 2 + 1):
                    best = max(best, row[cut] + row[width - cut])
                row[width] = best
        return revenue[m][n]
