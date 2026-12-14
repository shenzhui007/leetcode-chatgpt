from typing import List


class Solution:
    def minimumCost(self, n: int, edges: List[List[int]], query: List[List[int]]) -> List[int]:
        parent = list(range(n))
        size = [1] * n
        cost = [-1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v, weight in edges:
            a, b = find(u), find(v)
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
                cost[a] &= cost[b]
            # Parallel and cycle edges can also reduce a component's cost.
            cost[a] &= weight

        result = []
        for u, v in query:
            root = find(u)
            result.append(cost[root] if root == find(v) else -1)
        return result
