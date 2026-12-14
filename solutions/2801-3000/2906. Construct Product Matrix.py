from typing import List


class Solution:
    def constructProductMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        result = [[1] * n for _ in range(m)]
        prefix = 1
        for i in range(m):
            for j in range(n):
                result[i][j] = prefix
                prefix = prefix * grid[i][j] % 12345

        suffix = 1
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                result[i][j] = result[i][j] * suffix % 12345
                suffix = suffix * grid[i][j] % 12345
        return result
