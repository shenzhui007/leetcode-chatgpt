from typing import List
from collections import deque

class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        graph = [[] for _ in range(n)]
        indegree = [0]*n
        for a,b in relations:
            graph[a-1].append(b-1)
            indegree[b-1] += 1
        completion = time[:]
        queue = deque(i for i,d in enumerate(indegree) if d == 0)
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                completion[v] = max(completion[v],completion[u]+time[v])
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        return max(completion)
