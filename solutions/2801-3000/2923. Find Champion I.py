from typing import List


class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        champion = 0
        for team in range(1, len(grid)):
            if grid[team][champion]:
                champion = team
        return champion
