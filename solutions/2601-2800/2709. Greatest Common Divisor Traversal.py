from math import isqrt
from typing import List


class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        if 1 in nums:
            return len(nums) == 1

        limit = max(nums)
        factor = list(range(limit + 1))
        for p in range(2, isqrt(limit) + 1):
            if factor[p] == p:
                for x in range(p * p, limit + 1, p):
                    factor[x] = p

        parent = list(range(limit + 1))
        size = [1] * (limit + 1)

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # A prime acts as a shared vertex for all multiples in the input.
        values = set(nums)
        for value in values:
            x = value
            while x > 1:
                p = factor[x]
                a, b = find(value), find(p)
                if a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]
                while x % p == 0:
                    x //= p
        return len({find(x) for x in values}) == 1
