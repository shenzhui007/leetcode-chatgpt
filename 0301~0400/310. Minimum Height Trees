from collections import deque
from typing import List


class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]

        neighbors = [[] for _ in range(n)]
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        degree = [len(row) for row in neighbors]
        leaves = deque(i for i in range(n) if degree[i] == 1)
        remaining = n
        while remaining > 2:
            # Peel a whole layer. Keep adjacency lists intact and skip removed nodes.
            count = len(leaves)
            remaining -= count
            for _ in range(count):
                leaf = leaves.popleft()
                degree[leaf] = 0
                for parent in neighbors[leaf]:
                    if degree[parent] > 0:
                        degree[parent] -= 1
                        if degree[parent] == 1:
                            leaves.append(parent)
        return list(leaves)
