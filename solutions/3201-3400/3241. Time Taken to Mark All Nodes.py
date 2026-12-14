from typing import List


class Solution:
    def timeTaken(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        down = [0] * n
        for v in reversed(order[1:]):
            u = parent[v]
            down[u] = max(down[u], down[v] + 2 - v % 2)
        up = [0] * n
        for u in order:
            best = second = up[u]
            for v in graph[u]:
                if v != parent[u]:
                    d = down[v] + 2 - v % 2
                    if d >= best:
                        best, second = d, best
                    else:
                        second = max(second, d)
            for v in graph[u]:
                if v != parent[u]:
                    other = second if down[v] + 2 - v % 2 == best else best
                    up[v] = other + 2 - u % 2
        return [max(a, b) for a, b in zip(up, down)]
