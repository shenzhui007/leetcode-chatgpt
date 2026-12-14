from typing import List


class Solution:
    def countPairsOfConnectableServers(self, edges: List[List[int]], signalSpeed: int) -> List[int]:
        n = len(edges) + 1
        graph = [[] for _ in range(n)]
        for a, b, weight in edges:
            graph[a].append((b, weight))
            graph[b].append((a, weight))

        result = [0] * n
        for center in range(n):
            if len(graph[center]) < 2:
                continue
            seen = 0
            for neighbor, weight in graph[center]:
                size = 0
                stack = [(neighbor, center, weight)]
                while stack:
                    node, parent, distance = stack.pop()
                    if distance % signalSpeed == 0:
                        size += 1
                    for child, length in graph[node]:
                        if child != parent:
                            stack.append((child, node, distance + length))
                result[center] += seen * size
                seen += size
        return result
