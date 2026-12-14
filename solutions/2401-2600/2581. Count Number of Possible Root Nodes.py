from typing import List


class Solution:
    def rootCount(self, edges: List[List[int]], guesses: List[List[int]], k: int) -> int:
        n = len(edges) + 1
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        guessed = set(map(tuple, guesses))
        parent = [-1] * n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        score = [0] * n
        score[0] = sum((parent[v], v) in guessed for v in range(1, n))
        # Moving the root across an edge reverses only that edge.
        for v in order[1:]:
            u = parent[v]
            score[v] = score[u] - ((u, v) in guessed) + ((v, u) in guessed)
        return sum(count >= k for count in score)
