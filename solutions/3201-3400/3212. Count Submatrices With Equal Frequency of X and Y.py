from typing import List


class Solution:
    def numberOfSubmatrices(self, grid: List[List[str]]) -> int:
        balance = [0] * len(grid[0])
        first = len(balance)
        total = 0
        for row in grid:
            delta = 0
            for j, ch in enumerate(row):
                if ch == "X":
                    first = min(first, j)
                delta += (ch == "X") - (ch == "Y")
                balance[j] += delta
                if j >= first and balance[j] == 0:
                    total += 1
        return total
