from typing import List


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        rows, cols = len(matrix), len(matrix[0])

        def neighbors(row, col):
            for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                if 0 <= r < rows and 0 <= c < cols:
                    yield r, c

        # Peel local minima in layers, releasing each cell after all smaller neighbors.
        indegrees = [[0] * cols for _ in range(rows)]
        layer = []
        for row in range(rows):
            for col in range(cols):
                value = matrix[row][col]
                indegrees[row][col] = sum(matrix[r][c] < value for r, c in neighbors(row, col))
                if indegrees[row][col] == 0:
                    layer.append((row, col))

        length = 0
        while layer:
            length += 1
            following = []
            for row, col in layer:
                for r, c in neighbors(row, col):
                    if matrix[r][c] > matrix[row][col]:
                        indegrees[r][c] -= 1
                        if indegrees[r][c] == 0:
                            following.append((r, c))
            layer = following
        return length
