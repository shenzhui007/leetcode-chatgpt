from typing import List


class Solution:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        from collections import defaultdict
        rows = defaultdict(lambda: [n+1, 0])
        cols = defaultdict(lambda: [n+1, 0])
        for x, y in buildings:
            rows[x] = [min(rows[x][0], y), max(rows[x][1], y)]
            cols[y] = [min(cols[y][0], x), max(cols[y][1], x)]
        return sum(rows[x][0] < y < rows[x][1] and cols[y][0] < x < cols[y][1]
                   for x, y in buildings)
