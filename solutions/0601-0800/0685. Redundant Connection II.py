from typing import List

class Solution:
    def findRedundantDirectedConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        incoming = {}
        first = second = None
        for i, (u,v) in enumerate(edges):
            if v in incoming:
                first, second = incoming[v], i
            else:
                incoming[v] = i
        p = list(range(n+1))
        def find(x):
            while x != p[x]:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for i, (u,v) in enumerate(edges):
            if i == second:
                continue
            a,b = find(u),find(v)
            if a == b:
                return edges[first] if first is not None else edges[i]
            p[b] = a
        return edges[second]
