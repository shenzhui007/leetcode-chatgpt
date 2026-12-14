from collections import deque
from typing import List

class Solution:
    def getAncestors(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        graph = [[] for _ in range(n)]
        indegree = [0] * n
        for parent, child in edges:
            graph[parent].append(child)
            indegree[child] += 1

        ancestors = [0] * n
        ready = deque(i for i, degree in enumerate(indegree) if degree == 0)
        while ready:
            parent = ready.popleft()
            inherited = ancestors[parent] | (1 << parent)
            for child in graph[parent]:
                ancestors[child] |= inherited
                indegree[child] -= 1
                if indegree[child] == 0:
                    ready.append(child)

        result = []
        for bits in ancestors:
            nodes = []
            while bits:
                bit = bits & -bits
                nodes.append(bit.bit_length() - 1)
                bits ^= bit
            result.append(nodes)
        return result
