from collections import defaultdict
from typing import List

class Solution:
    def restoreArray(self, adjacentPairs: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        for u, v in adjacentPairs:
            graph[u].append(v)
            graph[v].append(u)
        start = next(node for node, links in graph.items() if len(links) == 1)
        result = [start, graph[start][0]]
        while len(result) < len(graph):
            prev, current = result[-2:]
            result.append(next(node for node in graph[current] if node != prev))
        return result
