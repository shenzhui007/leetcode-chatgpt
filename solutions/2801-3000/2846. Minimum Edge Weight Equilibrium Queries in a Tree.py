from typing import List


class Solution:
    def minOperationsQueries(self, n: int, edges: List[List[int]],
                             queries: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v, weight in edges:
            adj[u].append((v, weight))
            adj[v].append((u, weight))

        parent = [0] * n
        depth = [0] * n
        counts = [[0] * 27 for _ in range(n)]
        stack = [0]
        while stack:
            u = stack.pop()
            for v, weight in adj[u]:
                if v == parent[u]:
                    continue
                parent[v] = u
                depth[v] = depth[u] + 1
                counts[v] = counts[u].copy()
                counts[v][weight] += 1
                stack.append(v)

        up = [parent]
        for _ in range(1, n.bit_length()):
            prev = up[-1]
            up.append([prev[p] for p in prev])

        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            gap = depth[a] - depth[b]
            for i, jump in enumerate(up):
                if gap & (1 << i):
                    a = jump[a]
            if a == b:
                return a
            for jump in reversed(up):
                if jump[a] != jump[b]:
                    a, b = jump[a], jump[b]
            return parent[a]

        answer = []
        for a, b in queries:
            c = lca(a, b)
            length = depth[a] + depth[b] - 2 * depth[c]
            keep = max(x + y - 2 * z for x, y, z in zip(counts[a], counts[b], counts[c]))
            answer.append(length - keep)
        return answer
