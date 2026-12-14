from typing import List

class Solution:
    def maximumImportance(self, n: int, roads: List[List[int]]) -> int:
        degree = [0] * n
        for first, second in roads:
            degree[first] += 1
            degree[second] += 1
        return sum(rank * neighbors for rank, neighbors in enumerate(sorted(degree), 1))
