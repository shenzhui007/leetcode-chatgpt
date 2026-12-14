from typing import List


class Solution:
    def earliestActivationTimes(self, n: int, edges: List[List[int]], requiredSignals: List[int]) -> List[int]:
        from heapq import heappop, heappush
        adj = [[] for _ in range(n)]
        for u, v, delay in edges:
            adj[u].append((v, delay))
        need = requiredSignals.copy()
        need[0] = 1
        times = [-1] * n
        events = [(0, 0)]
        while events:
            time, u = heappop(events)
            need[u] -= 1
            if need[u] == 0:
                times[u] = time
                for v, delay in adj[u]:
                    heappush(events, (time + delay, v))
        return times
