from typing import List

class Solution:
    def maximalPathQuality(self, values: List[int], edges: List[List[int]], maxTime: int) -> int:
        graph = [[] for _ in values]
        for source, target, duration in edges:
            graph[source].append((target, duration))
            graph[target].append((source, duration))

        visits = [0] * len(values)
        visits[0] = 1
        best = values[0]

        def walk(node, remaining, quality):
            nonlocal best
            if node == 0:
                best = max(best, quality)
            for target, duration in graph[node]:
                if duration <= remaining:
                    added = values[target] if visits[target] == 0 else 0
                    visits[target] += 1
                    walk(target, remaining - duration, quality + added)
                    visits[target] -= 1

        walk(0, maxTime, values[0])
        return best
