from typing import List


class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        for i in range(k//2):
            a, b = grid[x+i], grid[x+k-1-i]
            a[y:y+k], b[y:y+k] = b[y:y+k], a[y:y+k]
        return grid
