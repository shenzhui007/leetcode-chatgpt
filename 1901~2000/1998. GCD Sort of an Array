from typing import List
from math import isqrt

class Solution:
    def gcdSort(self, nums: List[int]) -> bool:
        m = max(nums)
        factor = list(range(m+1))
        for p in range(2,isqrt(m)+1):
            if factor[p] == p:
                for x in range(p*p,m+1,p):
                    if factor[x] == x:
                        factor[x] = p
        parent = list(range(m+1))

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for value in set(nums):
            x = value
            while x > 1:
                p = factor[x]
                a,b = find(value),find(p)
                if a != b:
                    parent[a] = b
                while x%p == 0:
                    x //= p
        return all(find(a) == find(b) for a,b in zip(nums,sorted(nums)))
