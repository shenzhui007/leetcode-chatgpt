from typing import List

class Solution:
    def magnificentSets(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n + 1)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        def distances(start):
            depth = {start: 0}
            order = [start]
            for node in order:
                for neighbor in graph[node]:
                    if neighbor not in depth:
                        depth[neighbor] = depth[node] + 1
                        order.append(neighbor)
                    elif depth[neighbor] == depth[node]:
                        return None
            return depth

        remaining = set(range(1, n + 1))
        answer = 0
        while remaining:
            start = next(iter(remaining))
            component = distances(start)
            if component is None:
                return -1
            remaining.difference_update(component)
            deepest = max(component.values())
            for node in component:
                if node != start:
                    deepest = max(deepest, max(distances(node).values()))
            answer += deepest + 1
        return answer
