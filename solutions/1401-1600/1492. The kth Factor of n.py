from math import isqrt

class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        small, large = [], []
        for factor in range(1, isqrt(n) + 1):
            if n % factor == 0:
                small.append(factor)
                partner = n // factor
                if partner != factor:
                    large.append(partner)
        if k <= len(small):
            return small[k - 1]
        k -= len(small)
        return large[-k] if k <= len(large) else -1
