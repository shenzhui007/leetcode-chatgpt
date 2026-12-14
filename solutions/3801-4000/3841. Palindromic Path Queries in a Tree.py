from typing import List


class Solution:
    def palindromePath(self, n: int, edges: List[List[int]], s: str, queries: List[str]) -> List[bool]:
        g = [[] for _ in s]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        parent = [0]*n
        tin, tout = [0]*n, [0]*n
        stack = [0]
        clock = 0
        while stack:
            u = stack.pop()
            if u < 0:
                tout[~u] = clock+1
                continue
            clock += 1
            tin[u] = clock
            stack.append(~u)
            for v in g[u]:
                if v != parent[u]:
                    parent[v] = u
                    stack.append(v)
        up = [parent]
        for _ in range(n.bit_length()):
            up.append([up[-1][v] for v in up[-1]])

        def lca(a, b):
            if tin[a] <= tin[b] < tout[a]:
                return a
            for row in reversed(up):
                v = row[a]
                if not tin[v] <= tin[b] < tout[v]:
                    a = v
            return parent[a]

        bit = [0]*(n+1)
        masks = [0]*n

        def update(u, c):
            x = 1 << (ord(c)-97)
            delta = x ^ masks[u]
            masks[u] = x
            for i in (tin[u], tout[u]):
                while i <= n:
                    bit[i] ^= delta
                    i += i & -i

        def path(i):
            x = 0
            while i:
                x ^= bit[i]
                i &= i-1
            return x

        for u, c in enumerate(s):
            update(u, c)
        ans = []
        for q in queries:
            op, a, b = q.split()
            a = int(a)
            if op == "update":
                update(a, b)
            else:
                b = int(b)
                x = path(tin[a]) ^ path(tin[b]) ^ masks[lca(a, b)]
                ans.append(x.bit_count() <= 1)
        return ans
