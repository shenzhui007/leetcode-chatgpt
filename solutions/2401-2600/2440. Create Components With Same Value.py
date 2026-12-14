from math import isqrt
from typing import List

class Solution:
    def componentValue(self, nums: List[int], edges: List[List[int]]) -> int:
        graph = [[] for _ in nums]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * len(nums)
        order = [0]
        for node in order:
            for neighbor in graph[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    order.append(neighbor)

        total = sum(nums)
        lower = max(nums)
        targets = set()
        for divisor in range(1, isqrt(total) + 1):
            if total % divisor == 0:
                targets.update((divisor, total // divisor))

        for target in sorted(targets):
            if target < lower:
                continue
            sums = nums.copy()
            for node in reversed(order):
                subtotal = sums[node]
                if subtotal > target:
                    break
                if subtotal < target and node:
                    sums[parent[node]] += subtotal
            else:
                return total // target - 1
        return 0
