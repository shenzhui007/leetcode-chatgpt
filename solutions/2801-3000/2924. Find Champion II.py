from typing import List


class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        defeated = {loser for _, loser in edges}
        if len(defeated) != n - 1:
            return -1
        return next(team for team in range(n) if team not in defeated)
