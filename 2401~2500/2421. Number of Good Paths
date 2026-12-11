from collections import Counter
from itertools import groupby
from typing import List

class Solution:
    def numberOfGoodPaths(self, vals: List[int], edges: List[List[int]]) -> int:
        graph = [[] for _ in vals]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        parent = list(range(len(vals)))
        size = [1] * len(vals)

        def find(node):
            while parent[node] != node:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        def union(a, b):
            a, b = find(a), find(b)
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]

        answer = len(vals)
        nodes = sorted(range(len(vals)), key=vals.__getitem__)
        for value, group in groupby(nodes, key=vals.__getitem__):
            current = list(group)
            for node in current:
                for neighbor in graph[node]:
                    if vals[neighbor] <= value:
                        union(node, neighbor)
            counts = Counter(find(node) for node in current)
            answer += sum(count * (count - 1) // 2 for count in counts.values())
        return answer
