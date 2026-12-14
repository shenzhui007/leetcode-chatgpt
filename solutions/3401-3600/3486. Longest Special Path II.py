from typing import List


class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        graph = [[] for _ in nums]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        path = []
        last = {}
        best = (0, 1)
        stack = [(0, -1, 0, -1, -1)]
        while stack:
            u, p, dist, a, b = stack.pop()
            x = nums[u]
            if dist < 0:
                last[x] = a
                path.pop()
                continue
            old = last.get(x, -1)
            stack.append((u, p, -1, old, -1))
            a, b = sorted((a, b, old), reverse=True)[:2]
            last[x] = len(path)
            path.append(dist)
            best = min(best, (path[b+1]-dist, len(path)-b-1))
            for v, w in graph[u]:
                if v != p:
                    stack.append((v, u, dist+w, a, b))
        return [-best[0], best[1]]
