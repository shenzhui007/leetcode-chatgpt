from heapq import heappop, heappush
from math import inf
from typing import List


class Solution:
    def modifiedGraphEdges(self, n: int, edges: List[List[int]], source: int,
                           destination: int, target: int) -> List[List[int]]:
        result = [edge.copy() for edge in edges]
        graph = [[] for _ in range(n)]
        unknown = []
        for i, (a, b, weight) in enumerate(edges):
            graph[a].append((b, i))
            graph[b].append((a, i))
            if weight == -1:
                unknown.append(i)

        def shortest(count):
            # Enable a prefix of unknown edges. The others cost more than target.
            for j, i in enumerate(unknown):
                result[i][2] = 1 if j < count else 2_000_000_000
            dist = [inf] * n
            dist[source] = 0
            heap = [(0, source)]
            while heap:
                cost, u = heappop(heap)
                if cost != dist[u]:
                    continue
                if u == destination:
                    return cost
                for v, i in graph[u]:
                    candidate = cost + result[i][2]
                    if candidate < dist[v]:
                        dist[v] = candidate
                        heappush(heap, (candidate, v))
            return inf

        lo, hi = 0, len(unknown)
        fixed = shortest(lo)
        if fixed <= target:
            return result if fixed == target else []
        if shortest(hi) > target:
            return []

        while hi - lo > 1:
            mid = (lo + hi) // 2
            if shortest(mid) <= target:
                hi = mid
            else:
                lo = mid

        # Every path of length at most target uses the last enabled edge.
        distance = shortest(hi)
        result[unknown[hi - 1]][2] += target - distance
        return result
