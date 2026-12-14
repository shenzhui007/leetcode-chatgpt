from typing import List


class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        parent = [-1] * n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        size = [1] * n
        answer = [0] * n
        # Compute subtree sizes and distances with root 0.
        for v in reversed(order[1:]):
            u = parent[v]
            size[u] += size[v]
            answer[u] += answer[v] + size[v]

        # Moving the root to v decreases size[v] distances by one,
        # and increases all remaining distances by one.
        for v in order[1:]:
            answer[v] = answer[parent[v]] + n - 2 * size[v]
        return answer
