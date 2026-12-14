from heapq import heappop, heappush
from typing import List


class Solution:
    def leftmostBuildingQueries(self, heights: List[int], queries: List[List[int]]) -> List[int]:
        answer = [-1] * len(queries)
        waiting = [[] for _ in heights]
        for idx, (a, b) in enumerate(queries):
            if a > b:
                a, b = b, a
            if a == b or heights[a] < heights[b]:
                answer[idx] = b
            else:
                waiting[b].append((heights[a], idx))

        active = []
        for i, height in enumerate(heights):
            # Resolve each active query at the first strictly taller building.
            while active and active[0][0] < height:
                _, idx = heappop(active)
                answer[idx] = i
            for query in waiting[i]:
                heappush(active, query)
        return answer
