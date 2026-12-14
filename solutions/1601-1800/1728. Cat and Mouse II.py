from collections import deque
from typing import List

class Solution:
    def canMouseWin(self, grid: List[str], catJump: int, mouseJump: int) -> bool:
        cells = [(r, c) for r, row in enumerate(grid)
                 for c, value in enumerate(row) if value != '#']
        indices = {cell: i for i, cell in enumerate(cells)}
        start = {grid[r][c]: i for i, (r, c) in enumerate(cells)}
        n = len(cells)
        mouse, cat, food = (start[x] for x in 'MCF')

        def moves(jump):
            result = []
            for i, (r, c) in enumerate(cells):
                targets = [i]
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    for step in range(1, jump + 1):
                        dest = (r + dr * step, c + dc * step)
                        if dest not in indices:
                            break
                        targets.append(indices[dest])
                result.append(targets)
            return result

        paths = [moves(mouseJump), moves(catJump)]
        # Mark exactly the states from which the mouse can force a win.
        remaining = [[[len(paths[0][m]), len(paths[1][c])]
                      for c in range(n)] for m in range(n)]
        winning = [[[False, False] for _ in range(n)] for _ in range(n)]
        queue = deque()
        for c in range(n):
            if c != food:
                for turn in range(2):
                    winning[food][c][turn] = True
                    queue.append((food, c, turn, 0))

        while queue:
            m, c, turn, distance = queue.popleft()
            if (m, c, turn) == (mouse, cat, 0):
                return distance <= 1000
            if distance == 1000:
                continue
            previous = turn ^ 1
            # Jumps are reversible, so outgoing paths also give predecessors.
            for pos in paths[previous][m if previous == 0 else c]:
                pm, pc = (pos, c) if previous == 0 else (m, pos)
                if pm == pc or pc == food or winning[pm][pc][previous]:
                    continue
                remaining[pm][pc][previous] -= 1
                if previous == 0 or remaining[pm][pc][previous] == 0:
                    winning[pm][pc][previous] = True
                    queue.append((pm, pc, previous, distance + 1))
        return False
