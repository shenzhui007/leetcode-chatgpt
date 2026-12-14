from collections import deque
from typing import List


class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        adjacent = [[[] for _ in range(n)] for _ in range(2)]
        for color,edges in enumerate((redEdges,blueEdges)):
            for a,b in edges:
                adjacent[color][a].append(b)
        answer = [-1]*n
        seen = {(0,0),(0,1)}
        queue = deque([(0,0,0),(0,1,0)])
        while queue:
            node,color,d = queue.popleft()
            if answer[node] == -1:
                answer[node] = d
            for nxt in adjacent[color][node]:
                state = (nxt,1-color)
                if state not in seen:
                    seen.add(state)
                    queue.append((nxt,1-color,d+1))
        return answer
