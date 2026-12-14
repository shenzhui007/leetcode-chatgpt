from typing import List

class Solution:
    def rotateGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        for layer in range(min(m,n) // 2):
            top, left = layer, layer
            bottom, right = m - layer - 1, n - layer - 1
            ring = ([(top,c) for c in range(left,right)]
                    + [(r,right) for r in range(top,bottom)]
                    + [(bottom,c) for c in range(right,left,-1)]
                    + [(r,left) for r in range(bottom,top,-1)])
            values = [grid[r][c] for r,c in ring]
            shift = k % len(ring)
            for i,(r,c) in enumerate(ring):
                grid[r][c] = values[(i + shift) % len(ring)]
        return grid
