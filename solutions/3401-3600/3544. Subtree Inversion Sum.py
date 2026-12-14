from typing import List


class Solution:
    def subtreeInversionSum(self, edges: List[List[int]], nums: List[int], k: int) -> int:
        graph = [[] for _ in nums]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v in graph[u] if v != p)
        dp = {}
        for u, p in reversed(order):
            high = [nums[u]]*(k+1)
            low = [nums[u]]*(k+1)
            for v in graph[u]:
                if v == p:
                    continue
                a, b = dp.pop(v)
                for d in range(k+1):
                    high[d] += a[max(0, d-1)]
                    low[d] += b[max(0, d-1)]
            high[0], low[0] = max(high[0], -low[-1]), min(low[0], -high[-1])
            dp[u] = high, low
        return dp[0][0][0]
