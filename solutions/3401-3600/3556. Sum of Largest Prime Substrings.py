class Solution:
    def sumOfLargestPrimes(self, s: str) -> int:
        from math import isqrt

        def prime(x):
            return x > 1 and all(x%d for d in range(2, isqrt(x)+1))

        values = {int(s[i:j]) for j in range(1, len(s)+1) for i in range(j)}
        return sum(sorted(filter(prime, values))[-3:])
