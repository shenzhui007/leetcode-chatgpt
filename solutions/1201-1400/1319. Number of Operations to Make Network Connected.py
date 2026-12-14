from typing import List


class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        if len(connections)<n-1:
            return -1
        graph=[[] for _ in range(n)]
        for a,b in connections:
            graph[a].append(b)
            graph[b].append(a)
        seen=set()
        components=0
        for node in range(n):
            if node in seen:
                continue
            components+=1
            seen.add(node)
            stack=[node]
            while stack:
                current=stack.pop()
                for nxt in graph[current]:
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
        return components-1
