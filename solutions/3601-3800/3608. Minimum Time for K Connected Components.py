from typing import List


class Solution:
    def minTime(self, n: int, edges: List[List[int]], k: int) -> int:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v, t in sorted(edges, key=lambda e: -e[2]):
            a, b = find(u), find(v)
            if a != b:
                if n == k:
                    return t
                parent[a] = b
                n -= 1
        return 0
