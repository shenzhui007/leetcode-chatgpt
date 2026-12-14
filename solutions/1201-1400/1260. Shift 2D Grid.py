from typing import List


class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        n=len(grid[0])
        values=[value for row in grid for value in row]
        k%=len(values)
        if k:
            values=values[-k:]+values[:-k]
        return [values[i:i+n] for i in range(0,len(values),n)]
