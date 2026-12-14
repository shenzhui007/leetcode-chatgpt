from typing import List
from collections import deque

class Solution:
    def secondMinimum(self, n: int, edges: List[List[int]], time: int, change: int) -> int:
        graph = [[] for _ in range(n+1)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        first = [-1]*(n+1)
        second = [-1]*(n+1)
        first[1] = 0
        queue = deque([(1,0)])
        while second[n] == -1:
            u,length = queue.popleft()
            step = length+1
            for v in graph[u]:
                if first[v] == -1:
                    first[v] = step
                    queue.append((v,step))
                elif first[v] < step and second[v] == -1:
                    second[v] = step
                    queue.append((v,step))
        now = 0
        for _ in range(second[n]):
            if now//change%2:
                now += change-now%change
            now += time
        return now
