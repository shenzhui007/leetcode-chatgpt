class Solution:
    def hasSameDigits(self, s: str) -> bool:
        from math import comb
        n = len(s)-2
        digits = list(map(int, s))
        for prime in (2, 5):
            total = 0
            for i in range(n+1):
                a, b = n, i
                weight = 1
                while b and weight:
                    weight = weight * comb(a%prime, b%prime) % prime
                    a //= prime
                    b //= prime
                total += weight * (digits[i]-digits[i+1])
            if total % prime:
                return False
        return True
