from typing import List

class Solution:
    def minTime(self, n: int, edges: List[List[int]], hasApple: List[bool]) -> int:
        graph = [[] for _ in range(n)]
        for first, second in edges:
            graph[first].append(second)
            graph[second].append(first)

        parents = [-1] * n
        order = [0]
        for node in order:
            for neighbor in graph[node]:
                if neighbor != parents[node]:
                    parents[neighbor] = node
                    order.append(neighbor)

        needed = hasApple[:]
        cost = 0
        for node in reversed(order[1:]):
            if needed[node]:
                needed[parents[node]] = True
                cost += 2
        return cost
