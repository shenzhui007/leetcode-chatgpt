from typing import List


class Solution:
    def treeQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n+1)]
        for x, y, w in edges:
            graph[x].append((y, w))
            graph[y].append((x, w))
        tin = [0]*(n+1)
        tout = tin.copy()
        dist = tin.copy()
        weight = tin.copy()
        bit = tin.copy()
        clock = 0
        stack = [(1, 0)]
        while stack:
            u, p = stack.pop()
            if u < 0:
                tout[-u] = clock
                continue
            clock += 1
            tin[u] = clock
            stack.append((-u, p))
            for v, w in graph[u]:
                if v != p:
                    dist[v] = dist[u]+w
                    weight[v] = w
                    stack.append((v, u))

        def add(i, delta):
            while i <= n:
                bit[i] += delta
                i += i & -i

        ans = []
        for q in queries:
            if q[0] == 1:
                _, u, v, w = q
                if tin[u] > tin[v]:
                    v = u
                delta = w-weight[v]
                weight[v] = w
                add(tin[v], delta)
                add(tout[v]+1, -delta)
            else:
                i = tin[q[1]]
                total = dist[q[1]]
                while i:
                    total += bit[i]
                    i -= i & -i
                ans.append(total)
        return ans
