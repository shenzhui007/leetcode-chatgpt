from typing import List


class Solution:
    def maxPartitionFactor(self, points: List[List[int]]) -> int:
        n = len(points)
        parent = list(range(2*n))

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        edges = []
        for i, (x, y) in enumerate(points):
            for j, (a, b) in enumerate(points[:i]):
                edges.append((abs(x-a)+abs(y-b), i, j))
        for d, i, j in sorted(edges):
            if find(i) == find(j):
                return d
            parent[find(i)] = find(j+n)
            parent[find(j)] = find(i+n)
        return 0
