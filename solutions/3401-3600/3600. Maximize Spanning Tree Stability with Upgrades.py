from typing import List


class Solution:
    def maxStability(self, n: int, edges: List[List[int]], k: int) -> int:
        def possible(limit):
            parent = list(range(n))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            def join(u, v):
                a, b = find(u), find(v)
                parent[a] = b
                return a != b

            need = n-1
            for u, v, s, must in edges:
                if must:
                    if s < limit or not join(u, v):
                        return False
                    need -= 1
            for u, v, s, must in edges:
                if not must and s >= limit:
                    need -= join(u, v)
            if need > k:
                return False
            for u, v, s, must in edges:
                if not must and s < limit <= 2*s:
                    need -= join(u, v)
            return need == 0

        lo, hi = -1, 2*max(e[2] for e in edges)+1
        while hi-lo > 1:
            mid = (lo+hi)//2
            if possible(mid):
                lo = mid
            else:
                hi = mid
        return lo
