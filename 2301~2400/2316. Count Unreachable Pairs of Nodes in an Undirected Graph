from typing import List

class Solution:
    def countPairs(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        seen = bytearray(n)
        previous = answer = 0
        for start in range(n):
            if seen[start]:
                continue
            stack = [start]
            seen[start] = 1
            size = 0
            while stack:
                node = stack.pop()
                size += 1
                for neighbor in graph[node]:
                    if not seen[neighbor]:
                        seen[neighbor] = 1
                        stack.append(neighbor)
            answer += previous * size
            previous += size
        return answer
