from typing import List


class Solution:
    def minActivationCost(self, edges: List[List[int]], values: List[int]) -> int:
        adj = [[] for _ in values]
        for a, b, w in edges:
            adj[a].append((b, w))
            adj[b].append((a, w))
        order = [(0, -1)]
        for u, parent in order:
            order.extend((v, u) for v, w in adj[u] if v != parent)
        inf = 10**20
        dp = [[inf, inf] for _ in values]
        ans = inf
        for u, parent in reversed(order):
            bit = values[u].bit_count() % 2
            dp[u][bit] = 0
            for v, w in adj[u]:
                if v == parent:
                    continue
                for p in range(2):
                    ans = min(ans, dp[u][p] + dp[v][p] + w)
                for p in range(2):
                    dp[u][p ^ bit] = min(dp[u][p ^ bit], dp[v][p] + w)
        return ans if ans < inf else -1
