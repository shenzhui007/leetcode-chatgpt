from collections import deque
from typing import List


class Solution:
    def collectTheCoins(self, coins: List[int], edges: List[List[int]]) -> int:
        graph = [[] for _ in coins]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        degree = [len(row) for row in graph]
        leaves = deque(i for i, d in enumerate(degree) if d == 1 and not coins[i])

        def prune(u, keep_coins):
            degree[u] = 0
            for v in graph[u]:
                if degree[v]:
                    degree[v] -= 1
                    if degree[v] == 1 and not (keep_coins and coins[v]):
                        leaves.append(v)

        while leaves:
            prune(leaves.popleft(), True)
        # The collection radius covers the outer two layers of the remaining tree.
        leaves.extend(i for i, d in enumerate(degree) if d == 1)
        for _ in range(2):
            for _ in range(len(leaves)):
                prune(leaves.popleft(), False)
        return sum(degree)
