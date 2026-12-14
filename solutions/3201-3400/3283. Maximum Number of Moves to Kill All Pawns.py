from typing import List


class Solution:
    def maxMoves(self, kx: int, ky: int, positions: List[List[int]]) -> int:
        from functools import cache
        n = len(positions)
        distances = []
        for x, y in positions + [[kx, ky]]:
            dist = [[-1] * 50 for _ in range(50)]
            dist[x][y] = 0
            queue = [(x, y)]
            for a, b in queue:
                for dx, dy in ((1,2),(1,-2),(-1,2),(-1,-2),(2,1),(2,-1),(-2,1),(-2,-1)):
                    u, v = a + dx, b + dy
                    if 0 <= u < 50 and 0 <= v < 50 and dist[u][v] < 0:
                        dist[u][v] = dist[a][b] + 1
                        queue.append((u, v))
            distances.append([dist[u][v] for u, v in positions])

        @cache
        def play(i, mask):
            if not mask:
                return 0
            choose = max if (n - mask.bit_count()) % 2 == 0 else min
            return choose(distances[i][j] + play(j, mask ^ (1 << j))
                          for j in range(n) if mask & (1 << j))

        return play(n, (1 << n) - 1)
