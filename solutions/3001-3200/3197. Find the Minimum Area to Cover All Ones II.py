from typing import List


class Solution:
    def minimumSum(self, grid: List[List[int]]) -> int:
        def solve(g):
            m, n = len(g), len(g[0])

            def area(a, b, c, d):
                points = [(i, j) for i in range(a, b) for j in range(c, d) if g[i][j]]
                if not points:
                    return m * n
                x, y = zip(*points)
                return (max(x) - min(x) + 1) * (max(y) - min(y) + 1)

            best = m * n
            for i in range(1, m):
                top, bottom = area(0, i, 0, n), area(i, m, 0, n)
                for j in range(i + 1, m):
                    best = min(best, top + area(i, j, 0, n) + area(j, m, 0, n))
                for j in range(1, n):
                    best = min(best, top + area(i, m, 0, j) + area(i, m, j, n),
                               bottom + area(0, i, 0, j) + area(0, i, j, n))
            return best

        return min(solve(grid), solve(list(zip(*grid))))
