from typing import List

class Solution:
    def rangeAddQueries(self, n: int, queries: List[List[int]]) -> List[List[int]]:
        diff = [[0] * (n + 1) for _ in range(n + 1)]
        for top, left, bottom, right in queries:
            diff[top][left] += 1
            diff[top][right + 1] -= 1
            diff[bottom + 1][left] -= 1
            diff[bottom + 1][right + 1] += 1

        for row in range(n):
            horizontal = 0
            for col in range(n):
                horizontal += diff[row][col]
                diff[row][col] = horizontal + (diff[row - 1][col] if row else 0)
        return [row[:n] for row in diff[:n]]
