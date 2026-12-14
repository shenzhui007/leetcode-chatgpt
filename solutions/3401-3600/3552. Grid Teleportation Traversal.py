from typing import List


class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        from collections import defaultdict, deque
        m, n = len(matrix), len(matrix[0])
        portals = defaultdict(list)
        for i, row in enumerate(matrix):
            for j, c in enumerate(row):
                if c.isalpha():
                    portals[c].append((i, j))
        dist = [[m*n]*n for _ in range(m)]
        dist[0][0] = 0
        q = deque([(0, 0)])
        while q:
            i, j = q.popleft()
            d = dist[i][j]
            if i == m-1 and j == n-1:
                return d
            for a, b in portals.pop(matrix[i][j], ()):
                if dist[a][b] > d:
                    dist[a][b] = d
                    q.appendleft((a, b))
            for a, b in ((i+1,j), (i-1,j), (i,j+1), (i,j-1)):
                if 0 <= a < m and 0 <= b < n and matrix[a][b] != "#" and dist[a][b] > d+1:
                    dist[a][b] = d+1
                    q.append((a, b))
        return -1
