from typing import List

class Solution:
    def areConnected(self, n: int, threshold: int, queries: List[List[int]]) -> List[bool]:
        parent = list(range(n + 1))
        sizes = [1] * (n + 1)

        def find(vertex):
            while vertex != parent[vertex]:
                parent[vertex] = parent[parent[vertex]]
                vertex = parent[vertex]
            return vertex

        for divisor in range(threshold + 1, n // 2 + 1):
            for multiple in range(2 * divisor, n + 1, divisor):
                a, b = find(divisor), find(multiple)
                if a != b:
                    if sizes[a] < sizes[b]:
                        a, b = b, a
                    parent[b] = a
                    sizes[a] += sizes[b]
        return [find(a) == find(b) for a, b in queries]
