from math import comb
from typing import List

class Solution:
    def waysToFillArray(self, queries: List[List[int]]) -> List[int]:
        mod = 10**9 + 7

        def count(n, k):
            result = 1
            prime = 2
            while prime * prime <= k:
                exponent = 0
                while k % prime == 0:
                    exponent += 1
                    k //= prime
                if exponent:
                    result = result * comb(n + exponent - 1, exponent) % mod
                prime += 1
            if k > 1:
                result = result * n % mod
            return result

        return [count(n, k) for n, k in queries]
