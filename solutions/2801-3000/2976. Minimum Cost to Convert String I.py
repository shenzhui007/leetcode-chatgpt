from math import inf
from typing import List


class Solution:
    def minimumCost(self, source: str, target: str, original: List[str],
                    changed: List[str], cost: List[int]) -> int:
        dist = [[inf] * 26 for _ in range(26)]
        for i in range(26):
            dist[i][i] = 0
        for a, b, price in zip(original, changed, cost):
            i, j = ord(a) - 97, ord(b) - 97
            dist[i][j] = min(dist[i][j], price)

        for k in range(26):
            for row in dist:
                if row[k] == inf:
                    continue
                for j in range(26):
                    row[j] = min(row[j], row[k] + dist[k][j])

        total = sum(dist[ord(a) - 97][ord(b) - 97] for a, b in zip(source, target))
        return total if total < inf else -1
