class Solution:
    def nonSpecialCount(self, l: int, r: int) -> int:
        from math import isqrt
        n = isqrt(r)
        prime = [True] * (n + 1)
        total = r - l + 1
        for p in range(2, n + 1):
            if prime[p]:
                total -= p * p >= l
                for j in range(p * p, n + 1, p):
                    prime[j] = False
        return total
