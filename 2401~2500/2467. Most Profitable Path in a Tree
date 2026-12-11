from math import inf
from typing import List

class Solution:
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        graph = [[] for _ in amount]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        parent = [-1] * len(amount)
        order = [0]
        for node in order:
            for neighbor in graph[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    order.append(neighbor)

        bob_time = [inf] * len(amount)
        time = 0
        while bob != -1:
            bob_time[bob] = time
            time += 1
            bob = parent[bob]

        depths = [0] * len(amount)
        profit = [0] * len(amount)
        best = -inf
        for node in order:
            ancestor = parent[node]
            if ancestor != -1:
                depths[node] = depths[ancestor] + 1
                profit[node] = profit[ancestor]
            if depths[node] < bob_time[node]:
                profit[node] += amount[node]
            elif depths[node] == bob_time[node]:
                profit[node] += amount[node] // 2
            if node and len(graph[node]) == 1:
                best = max(best, profit[node])
        return best
