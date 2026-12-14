from typing import List

class Solution:
    def maxOutput(self, n: int, edges: List[List[int]], price: List[int]) -> int:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * n
        order = [0]
        for node in order:
            for neighbor in graph[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    order.append(neighbor)

        full = price.copy()
        omitted = [0] * n
        answer = 0
        for node in reversed(order[1:]):
            ancestor = parent[node]
            answer = max(answer, full[ancestor] + omitted[node], omitted[ancestor] + full[node])
            full[ancestor] = max(full[ancestor], price[ancestor] + full[node])
            omitted[ancestor] = max(omitted[ancestor], price[ancestor] + omitted[node])
        return answer
