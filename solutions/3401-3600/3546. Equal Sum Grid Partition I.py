from typing import List


class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        total = sum(map(sum, grid))
        for rows in (grid, zip(*grid)):
            prefix = 0
            for row in rows:
                prefix += sum(row)
                if 2*prefix == total:
                    return True
        return False
