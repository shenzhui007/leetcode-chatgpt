from typing import List


class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        graph = [[] for _ in nums]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        last = {}
        path = []
        best = (0, 1)
        stack = [(0, -1, 0, 0)]
        while stack:
            u, parent, dist, left = stack.pop()
            x = nums[u]
            if dist < 0:
                last[x] = left
                path.pop()
                continue
            old = last.get(x, -1)
            stack.append((u, parent, -1, old))
            left = max(left, old+1)
            last[x] = len(path)
            path.append(dist)
            best = min(best, (path[left]-dist, len(path)-left))
            for v, w in graph[u]:
                if v != parent:
                    stack.append((v, u, dist+w, left))
        return [-best[0], best[1]]
