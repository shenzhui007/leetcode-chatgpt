from math import isqrt
from typing import List


class Solution:
    def countPaths(self, n: int, edges: List[List[int]]) -> int:
        prime = bytearray([1]) * (n + 1)
        prime[0] = prime[1] = 0
        for p in range(2, isqrt(n) + 1):
            if prime[p]:
                prime[p * p::p] = bytes((n - p * p) // p + 1)

        adj = [[] for _ in range(n + 1)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        parent = [0] * (n + 1)
        order = [1]
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        # Count downward paths with zero or one prime, including each node itself.
        zero = [1 - p for p in prime]
        one = list(prime)
        answer = 0
        for u in reversed(order):
            if u == 1:
                break
            p = parent[u]
            answer += zero[p] * one[u] + one[p] * zero[u]
            if prime[p]:
                one[p] += zero[u]
            else:
                zero[p] += zero[u]
                one[p] += one[u]
        return answer
