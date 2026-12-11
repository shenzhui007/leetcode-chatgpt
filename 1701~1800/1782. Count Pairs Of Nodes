from collections import Counter
from typing import List

class Solution:
    def countPairs(self, n: int, edges: List[List[int]], queries: List[int]) -> List[int]:
        degree = [0] * (n + 1)
        shared = Counter()
        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
            if u > v:
                u, v = v, u
            shared[u, v] += 1
        ordered = sorted(degree[1:])
        result = []
        for query in queries:
            left, right = 0, n - 1
            count = 0
            while left < right:
                if ordered[left] + ordered[right] > query:
                    count += right - left
                    right -= 1
                else:
                    left += 1
            for (u, v), copies in shared.items():
                total = degree[u] + degree[v]
                if total > query >= total - copies:
                    count -= 1
            result.append(count)
        return result
