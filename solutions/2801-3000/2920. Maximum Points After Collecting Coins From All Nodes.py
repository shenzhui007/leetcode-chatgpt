from typing import List


class Solution:
    def maximumPoints(self, edges: List[List[int]], coins: List[int], k: int) -> int:
        n = len(coins)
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

        # After enough halvings every coin count is zero.
        halved = [0] * n
        for shift in range(max(coins).bit_length() - 1, -1, -1):
            current = [0] * n
            for u in reversed(order):
                value = coins[u] >> shift
                full, half = value - k, value // 2
                for v in graph[u]:
                    if v != parent[u]:
                        full += current[v]
                        half += halved[v]
                current[u] = max(full, half)
            halved = current
        return halved[0]
