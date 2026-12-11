from math import gcd
from typing import List

class Solution:
    def getCoprimes(self, nums: List[int], edges: List[List[int]]) -> List[int]:
        n = len(nums)
        graph = [[] for _ in nums]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        coprimes = [[v for v in range(1, 51) if gcd(x, v) == 1] for x in range(51)]
        ancestors = [[] for _ in range(51)]
        answer = [-1] * n
        stack = [(0, -1, 0, False)]
        while stack:
            node, parent, depth, leaving = stack.pop()
            value = nums[node]
            if leaving:
                ancestors[value].pop()
                continue
            best_depth = -1
            for neighbor_value in coprimes[value]:
                if ancestors[neighbor_value]:
                    prior_depth, prior = ancestors[neighbor_value][-1]
                    if prior_depth > best_depth:
                        best_depth, answer[node] = prior_depth, prior
            ancestors[value].append((depth, node))
            stack.append((node, parent, depth, True))
            for child in graph[node]:
                if child != parent:
                    stack.append((child, node, depth + 1, False))
        return answer
