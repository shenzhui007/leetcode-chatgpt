class Solution:
    def maxNiceDivisors(self, primeFactors: int) -> int:
        if primeFactors <= 3:
            return primeFactors
        mod = 10**9 + 7
        quotient, remainder = divmod(primeFactors, 3)
        if remainder == 0:
            return pow(3, quotient, mod)
        if remainder == 1:
            return 4 * pow(3, quotient - 1, mod) % mod
        return 2 * pow(3, quotient, mod) % mod
