from typing import List


class Solution:
    def minimumTotalPrice(self, n: int, edges: List[List[int]], price: List[int],
                          trips: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visits = [0] * n

        def mark_path(u, parent, target):
            if u == target:
                visits[u] += 1
                return True
            for v in adj[u]:
                if v != parent and mark_path(v, u, target):
                    visits[u] += 1
                    return True
            return False

        for start, end in trips:
            mark_path(start, -1, end)

        def costs(u, parent):
            full = visits[u] * price[u]
            half = full // 2
            for v in adj[u]:
                if v != parent:
                    child_full, child_half = costs(v, u)
                    full += min(child_full, child_half)
                    half += child_full
            return full, half

        return min(costs(0, -1))
