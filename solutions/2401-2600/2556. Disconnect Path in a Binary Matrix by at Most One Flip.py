from typing import List


class Solution:
    def isPossibleToCutPath(self, grid: List[List[int]]) -> bool:
        rows, cols = len(grid), len(grid[0])
        reachable = [bytearray(cols) for _ in range(rows)]
        reachable[0][0] = 1
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] and ((r and reachable[r - 1][c]) or (c and reachable[r][c - 1])):
                    reachable[r][c] = 1
        if not reachable[-1][-1]:
            return True

        # Every path uses exactly one cell with each fixed r + c.
        width = [0] * (rows + cols - 1)
        to_end = bytearray(cols)
        to_end[-1] = 1
        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                to_end[c] = grid[r][c] and (to_end[c] or (c + 1 < cols and to_end[c + 1]))
                if to_end[c] and reachable[r][c]:
                    width[r + c] += 1
        return 1 in width[1:-1]
