from collections import defaultdict
from typing import List

class Solution:
    def countSubTrees(self, n: int, edges: List[List[int]], labels: str) -> List[int]:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        counts = defaultdict(int)
        result = [0] * n
        stack = [(0, -1, False)]
        while stack:
            node, parent, leaving = stack.pop()
            label = labels[node]
            if leaving:
                result[node] = counts[label] - result[node]
                continue
            result[node] = counts[label]
            counts[label] += 1
            stack.append((node, parent, True))
            for child in graph[node]:
                if child != parent:
                    stack.append((child, node, False))
        return result
