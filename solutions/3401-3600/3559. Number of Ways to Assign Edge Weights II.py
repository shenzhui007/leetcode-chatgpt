from typing import List


class Solution:
    def assignEdgeWeights(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        n = len(edges)+2
        graph = [[] for _ in range(n)]
        for a, b in edges:
            w = 1
            graph[a].append((b, w))
            graph[b].append((a, w))
        depth = [0]*n
        up = [[0]*n]
        stack = [1]
        while stack:
            u = stack.pop()
            for v, w in graph[u]:
                if v != up[0][u]:
                    up[0][v] = u
                    depth[v] = depth[u]+1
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

        return [pow(2, depth[a]+depth[b]-2*depth[lca(a,b)]-1, 1000000007) if a != b else 0
                for a, b in queries]
