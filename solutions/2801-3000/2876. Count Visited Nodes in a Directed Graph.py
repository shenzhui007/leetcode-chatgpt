from collections import deque
from typing import List


class Solution:
    def countVisitedNodes(self, edges: List[int]) -> List[int]:
        n = len(edges)
        indegree = [0] * n
        for v in edges:
            indegree[v] += 1

        queue = deque(i for i in range(n) if indegree[i] == 0)
        removed = []
        while queue:
            u = queue.popleft()
            removed.append(u)
            v = edges[u]
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

        # The remaining nodes form disjoint directed cycles.
        answer = [0] * n
        for start in range(n):
            if indegree[start] and not answer[start]:
                cycle = [start]
                u = edges[start]
                while u != start:
                    cycle.append(u)
                    u = edges[u]
                for u in cycle:
                    answer[u] = len(cycle)

        for u in reversed(removed):
            answer[u] = answer[edges[u]] + 1
        return answer
