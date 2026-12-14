from typing import List


class Solution:
    def kthSmallest(self, par: List[int], vals: List[int], queries: List[List[int]]) -> List[int]:
        n = len(vals)
        children = [[] for _ in vals]
        for i in range(1, n):
            children[par[i]].append(i)
        order = [0]
        path = vals.copy()
        for u in order:
            for v in children[u]:
                path[v] ^= path[u]
                order.append(v)
        narvetholi = queries
        pending = [[] for _ in vals]
        for i, (u, k) in enumerate(narvetholi):
            pending[u].append((i, k))
        bits = max(path).bit_length()

        def merge(a, b):
            if not a or not b:
                return a or b
            if len(a) == 1:
                return a
            for j in (1, 2):
                a[j] = merge(a[j], b[j])
            a[0] = sum(c[0] for c in a[1:] if c)
            return a

        roots = [None]*n
        ans = [-1]*len(queries)
        for u in reversed(order):
            root = [1]
            for j in range(bits):
                root = [1, None, root] if path[u] >> j & 1 else [1, root, None]
            for v in children[u]:
                root = merge(root, roots[v])
                roots[v] = None
            roots[u] = root
            for i, k in pending[u]:
                if k > root[0]:
                    continue
                node = root
                x = 0
                for _ in range(bits):
                    left = node[1][0] if node[1] else 0
                    x *= 2
                    if k <= left:
                        node = node[1]
                    else:
                        k -= left
                        x += 1
                        node = node[2]
                ans[i] = x
        return ans
