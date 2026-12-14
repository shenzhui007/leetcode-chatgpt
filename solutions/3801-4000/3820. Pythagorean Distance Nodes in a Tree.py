from typing import List


class Solution:
    def specialNodes(self, n: int, edges: List[List[int]], x: int, y: int, z: int) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        def dist(root):
            a = [-1]*n
            a[root] = 0
            q = [root]
            for u in q:
                for v in g[u]:
                    if a[v] == -1:
                        a[v] = a[u]+1
                        q.append(v)
            return a

        ans = 0
        for triple in zip(dist(x), dist(y), dist(z)):
            a, b, c = sorted(triple)
            ans += a*a+b*b == c*c
        return ans
