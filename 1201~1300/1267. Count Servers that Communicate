from typing import List


class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        rows=[sum(row) for row in grid]
        cols=[sum(col) for col in zip(*grid)]
        return sum(value==1 and (rows[r]>1 or cols[c]>1)
                   for r,row in enumerate(grid) for c,value in enumerate(row))
