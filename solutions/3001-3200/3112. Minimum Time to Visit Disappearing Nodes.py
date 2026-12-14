from heapq import heappop, heappush
from typing import List


class Solution:
    def minimumTime(self, n: int, edges: List[List[int]], disappear: List[int]) -> List[int]:
        graph = [[] for _ in range(n)]
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))

        arrival = [-1] * n
        arrival[0] = 0
        heap = [(0, 0)]
        while heap:
            time, u = heappop(heap)
            if time != arrival[u]:
                continue
            for v, length in graph[u]:
                nxt = time + length
                if nxt < disappear[v] and (arrival[v] == -1 or nxt < arrival[v]):
                    arrival[v] = nxt
                    heappush(heap, (nxt, v))
        return arrival
