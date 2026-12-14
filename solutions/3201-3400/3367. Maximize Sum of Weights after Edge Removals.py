from typing import List


class Solution:
    def maximizeSumOfWeights(self, edges: List[List[int]], k: int) -> int:
        n = len(edges)+1
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v, w in graph[u] if v != p)
        free = [0] * n
        used = [0] * n
        for u, p in reversed(order):
            base = 0
            gains = []
            for v, w in graph[u]:
                if v != p:
                    base += free[v]
                    gains.append(max(0, used[v] + w - free[v]))
            gains.sort(reverse=True)
            free[u] = base + sum(gains[:k])
            used[u] = base + sum(gains[:k-1])
        return free[0]
