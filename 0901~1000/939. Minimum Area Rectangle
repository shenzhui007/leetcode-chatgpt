from collections import defaultdict
from itertools import combinations
from typing import List


class Solution:
    def minAreaRect(self, points: List[List[int]]) -> int:
        columns = defaultdict(list)
        for x, y in points:
            columns[x].append(y)

        last = {}
        best = float("inf")
        for x in sorted(columns):
            for y1, y2 in combinations(sorted(columns[x]), 2):
                pair = (y1, y2)
                if pair in last:
                    best = min(best, (x - last[pair]) * (y2 - y1))
                last[pair] = x
        return best if best != float("inf") else 0
