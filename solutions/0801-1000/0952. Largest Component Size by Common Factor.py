from math import isqrt
from typing import List


class Solution:
    def largestComponentSize(self, nums: List[int]) -> int:
        n = len(nums)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            a, b = find(a), find(b)
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]

        limit = isqrt(max(nums))
        prime = [True] * (limit + 1)
        primes = []
        for p in range(2, limit + 1):
            if prime[p]:
                primes.append(p)
                for multiple in range(p*p, limit + 1, p):
                    prime[multiple] = False

        owner = {}
        for i, value in enumerate(nums):
            for p in primes:
                if p*p > value:
                    break
                if value % p == 0:
                    union(i, owner.setdefault(p, i))
                    while value % p == 0:
                        value //= p
            if value > 1:
                union(i, owner.setdefault(value, i))
        return max(size)
