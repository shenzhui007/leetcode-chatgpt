from collections import defaultdict
from typing import List

class Solution:
    def checkWays(self, pairs: List[List[int]]) -> int:
        neighbors = defaultdict(set)
        for u, v in pairs:
            neighbors[u].add(v)
            neighbors[v].add(u)
        root = next((x for x in neighbors if len(neighbors[x]) == len(neighbors) - 1), None)
        if root is None:
            return 0
        ways = 1
        for node, links in neighbors.items():
            if node == root:
                continue
            degree = len(links)
            parent = min((x for x in links if len(neighbors[x]) >= degree),
                         key=lambda x: len(neighbors[x]), default=None)
            if parent is None or not (links - {parent}) <= neighbors[parent]:
                return 0
            if len(neighbors[parent]) == degree:
                ways = 2
        return ways
