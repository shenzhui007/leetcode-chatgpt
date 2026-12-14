from typing import List


class Solution:
    def placedCoins(self, edges: List[List[int]], cost: List[int]) -> List[int]:
        n = len(cost)
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        parent = [-1] * n
        order = [0]
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        coins = [1] * n
        extremes = [[x] for x in cost]
        for u in reversed(order):
            values = extremes[u]
            if len(values) >= 3:
                coins[u] = max(0, values[-1] * values[-2] * values[-3],
                               values[-1] * values[0] * values[1])
            if u != 0:
                # Keep two smallest and three largest costs, without duplicates of a node.
                p = parent[u]
                merged = sorted(extremes[p] + values)
                extremes[p] = merged if len(merged) <= 5 else merged[:2] + merged[-3:]
        return coins
