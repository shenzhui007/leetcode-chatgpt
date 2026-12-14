from typing import List


class Solution:
    def satisfiesConditions(self, grid: List[List[int]]) -> bool:
        first = grid[0]
        return (all(row == first for row in grid)
                and all(first[i] != first[i - 1] for i in range(1, len(first))))
