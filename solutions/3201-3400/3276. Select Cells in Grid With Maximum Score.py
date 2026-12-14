from typing import List


class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        rows = {}
        for i, row in enumerate(grid):
            for x in row:
                rows.setdefault(x, set()).add(i)
        match = {}

        def place(x):
            for i in rows[x]:
                if i in used:
                    continue
                used.add(i)
                if i not in match or place(match[i]):
                    match[i] = x
                    return True
            return False

        total = 0
        for x in sorted(rows, reverse=True):
            used = set()
            if place(x):
                total += x
        return total
