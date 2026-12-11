from typing import List

class Solution:
    def distanceLimitedPathsExist(self, n: int, edgeList: List[List[int]],
                                  queries: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        sizes = [1] * n

        def find(node):
            while parent[node] != node:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        edges = sorted((weight, a, b) for a, b, weight in edgeList)
        ordered = sorted((limit, a, b, i) for i, (a, b, limit) in enumerate(queries))
        result = [False] * len(queries)
        edge = 0
        for limit, a, b, index in ordered:
            while edge < len(edges) and edges[edge][0] < limit:
                _, start, end = edges[edge]
                x, y = find(start), find(end)
                if x != y:
                    if sizes[x] < sizes[y]:
                        x, y = y, x
                    parent[y] = x
                    sizes[x] += sizes[y]
                edge += 1
            result[index] = find(a) == find(b)
        return result
