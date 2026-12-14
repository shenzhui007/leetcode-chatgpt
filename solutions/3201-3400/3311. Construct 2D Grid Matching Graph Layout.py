from typing import List


class Solution:
    def constructGridLayout(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        start = min(range(n), key=lambda i: len(graph[i]))
        row = [start]
        if len(graph[start]) > 1:
            row.append(min(graph[start], key=lambda i: len(graph[i])))
            while len(graph[row[-1]]) != 2:
                row.append(next(v for v in graph[row[-1]] if v != row[-2] and len(graph[v]) < 4))
        seen = set(row)
        grid = [row]
        while len(seen) < n:
            row = [next(v for v in graph[u] if v not in seen) for u in row]
            seen.update(row)
            grid.append(row)
        return grid
