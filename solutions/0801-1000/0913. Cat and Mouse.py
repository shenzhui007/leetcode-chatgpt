from collections import deque
from typing import List


class Solution:
    def catMouseGame(self, graph: List[List[int]]) -> int:
        n = len(graph)
        MOUSE, CAT = 1, 2
        color = [[[0, 0] for _ in range(n)] for _ in range(n)]
        degree = [[[len(graph[m]), sum(v != 0 for v in graph[c])]
                   for c in range(n)] for m in range(n)]
        queue = deque()

        def resolve(m, c, turn, winner):
            if color[m][c][turn] == 0:
                color[m][c][turn] = winner
                queue.append((m, c, turn, winner))

        for c in range(1, n):
            for turn in (0, 1):
                resolve(0, c, turn, MOUSE)
                resolve(c, c, turn, CAT)

        while queue:
            m, c, turn, winner = queue.popleft()
            if turn == 0:
                parents = ((m, previous, 1) for previous in graph[c] if previous != 0)
            else:
                parents = ((previous, c, 0) for previous in graph[m])
            for pm, pc, pt in parents:
                if color[pm][pc][pt]:
                    continue
                player = MOUSE if pt == 0 else CAT
                if winner == player:
                    resolve(pm, pc, pt, winner)
                else:
                    degree[pm][pc][pt] -= 1
                    if degree[pm][pc][pt] == 0:
                        resolve(pm, pc, pt, winner)
        return color[1][2][0]
