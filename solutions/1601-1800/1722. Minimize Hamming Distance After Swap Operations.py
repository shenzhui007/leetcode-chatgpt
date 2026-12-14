from collections import Counter, defaultdict
from typing import List

class Solution:
    def minimumHammingDistance(self, source: List[int], target: List[int], allowedSwaps: List[List[int]]) -> int:
        parent = list(range(len(source)))
        size = [1] * len(source)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in allowedSwaps:
            u, v = find(u), find(v)
            if u == v:
                continue
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
        counts = defaultdict(Counter)
        for i, value in enumerate(source):
            counts[find(i)][value] += 1
        distance = 0
        for i, value in enumerate(target):
            count = counts[find(i)]
            if count[value]:
                count[value] -= 1
            else:
                distance += 1
        return distance
