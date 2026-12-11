from typing import List
import heapq

class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for a,b,t in roads:
            graph[a].append((b,t))
            graph[b].append((a,t))
        dist = [float('inf')]*n
        ways = [0]*n
        dist[0],ways[0] = 0,1
        heap = [(0,0)]
        mod = 10**9+7
        while heap:
            d,u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            for v,t in graph[u]:
                nd = d+t
                if nd < dist[v]:
                    dist[v],ways[v] = nd,ways[u]
                    heapq.heappush(heap,(nd,v))
                elif nd == dist[v]:
                    ways[v] = (ways[v]+ways[u])%mod
        return ways[-1]
