from typing import List


class Solution:
    def findMedian(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for a, b, w in edges:
            graph[a].append((b, w))
            graph[b].append((a, w))
        depth = [0]*n
        dist = [0]*n
        up = [[0]*n]
        stack = [0]
        while stack:
            u = stack.pop()
            for v, w in graph[u]:
                if v != up[0][u]:
                    up[0][v] = u
                    depth[v] = depth[u]+1
                    dist[v] = dist[u]+w
                    stack.append(v)
        for _ in range(n.bit_length()):
            row = up[-1]
            up.append([row[x] for x in row])

        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            delta = depth[a]-depth[b]
            for i, row in enumerate(up):
                if delta >> i & 1:
                    a = row[a]
            if a == b:
                return a
            for row in reversed(up):
                if row[a] != row[b]:
                    a, b = row[a], row[b]
            return up[0][a]

        ans = []
        for a, b in queries:
            c = lca(a, b)
            total = dist[a]+dist[b]-2*dist[c]
            if not total:
                ans.append(a)
            elif 2*(dist[a]-dist[c]) >= total:
                u = a
                for row in reversed(up):
                    if 2*(dist[a]-dist[row[u]]) < total:
                        u = row[u]
                ans.append(up[0][u])
            else:
                u = b
                for row in reversed(up):
                    if 2*(dist[b]-dist[row[u]]) <= total:
                        u = row[u]
                ans.append(u)
        return ans
