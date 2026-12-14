from math import isqrt
from typing import List


class Solution:
    def findPrimePairs(self, n: int) -> List[List[int]]:
        prime = bytearray([1]) * (n + 1)
        prime[0] = prime[1] = 0
        for p in range(2, isqrt(n) + 1):
            if prime[p]:
                start = p * p
                prime[start::p] = bytes((n - start) // p + 1)
        return [[x, n - x] for x in range(2, n // 2 + 1) if prime[x] and prime[n - x]]
