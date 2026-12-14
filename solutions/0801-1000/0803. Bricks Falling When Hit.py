from typing import List


class Solution:
    def hitBricks(self, grid: List[List[int]], hits: List[List[int]]) -> List[int]:
        m, n = len(grid), len(grid[0])
        roof = m * n
        parent = list(range(roof + 1))
        size = [1] * (roof + 1)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x, y):
            x, y = find(x), find(y)
            if x == y:
                return
            if size[x] < size[y]:
                x, y = y, x
            parent[y] = x
            size[x] += size[y]

        remaining = [row[:] for row in grid]
        for r, c in hits:
            remaining[r][c] -= 1

        for r in range(m):
            for c in range(n):
                if remaining[r][c] != 1:
                    continue
                index = r * n + c
                if r == 0:
                    union(index, roof)
                elif remaining[r - 1][c] == 1:
                    union(index, index - n)
                if c > 0 and remaining[r][c - 1] == 1:
                    union(index, index - 1)

        # Restore hits backwards. Newly roof-connected bricks are the ones
        # that would have fallen in the matching forward step.
        answer = [0] * len(hits)
        for i in range(len(hits) - 1, -1, -1):
            r, c = hits[i]
            remaining[r][c] += 1
            if remaining[r][c] != 1:
                continue
            before = size[find(roof)]
            index = r * n + c
            if r == 0:
                union(index, roof)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and remaining[nr][nc] == 1:
                    union(index, nr * n + nc)
            answer[i] = max(0, size[find(roof)] - before - 1)
        return answer
