from typing import List


class Solution:
    def maxKDivisibleComponents(self, n: int, edges: List[List[int]],
                                values: List[int], k: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        parent = [-1] * n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        sums = values.copy()
        components = 0
        for u in reversed(order):
            if sums[u] % k == 0:
                components += 1
            elif parent[u] != -1:
                sums[parent[u]] += sums[u]
        return components
