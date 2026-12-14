from typing import List
from collections import deque

class Solution:
    def networkBecomesIdle(self, edges: List[List[int]], patience: List[int]) -> int:
        n = len(patience)
        graph = [[] for _ in range(n)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        dist = [-1]*n
        dist[0] = 0
        queue = deque([0])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if dist[v] == -1:
                    dist[v] = dist[u]+1
                    queue.append(v)
        answer = 0
        for i in range(1,n):
            round_trip = 2*dist[i]
            last = ((round_trip-1)//patience[i])*patience[i]
            answer = max(answer,last+round_trip+1)
        return answer
