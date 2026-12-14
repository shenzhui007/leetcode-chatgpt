from typing import List


class Solution:
    def gardenNoAdj(self, n: int, paths: List[List[int]]) -> List[int]:
        adjacent = [[] for _ in range(n)]
        for u, v in paths:
            adjacent[u-1].append(v-1)
            adjacent[v-1].append(u-1)
        colors = [0]*n
        for i, neighbors in enumerate(adjacent):
            used = {colors[j] for j in neighbors}
            colors[i] = next(c for c in range(1,5) if c not in used)
        return colors
