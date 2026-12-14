from typing import List


class Solution:
    def differenceOfDistinctValues(self, grid: List[List[int]]) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        answer = [[0] * n for _ in range(m)]
        for offset in range(1 - n, m):
            r, c = max(0, offset), max(0, -offset)
            length = min(m - r, n - c)
            seen = set()
            for i in range(length):
                answer[r + i][c + i] = len(seen)
                seen.add(grid[r + i][c + i])
            seen.clear()
            for i in range(length - 1, -1, -1):
                x, y = r + i, c + i
                answer[x][y] = abs(answer[x][y] - len(seen))
                seen.add(grid[x][y])
        return answer
