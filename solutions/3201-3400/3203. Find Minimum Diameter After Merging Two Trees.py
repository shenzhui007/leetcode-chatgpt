from typing import List


class Solution:
    def minimumDiameterAfterMerge(self, edges1: List[List[int]], edges2: List[List[int]]) -> int:
        def diameter(edges):
            graph = [[] for _ in range(len(edges) + 1)]
            for a, b in edges:
                graph[a].append(b)
                graph[b].append(a)

            def far(start):
                best = (0, start)
                stack = [(start, -1, 0)]
                while stack:
                    u, parent, d = stack.pop()
                    best = max(best, (d, u))
                    for v in graph[u]:
                        if v != parent:
                            stack.append((v, u, d + 1))
                return best

            return far(far(0)[1])[0]

        a, b = diameter(edges1), diameter(edges2)
        return max(a, b, (a + 1) // 2 + (b + 1) // 2 + 1)
