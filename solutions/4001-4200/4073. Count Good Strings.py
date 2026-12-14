class Solution:
    def countGoodStrings(self, n: int) -> int:
        mod = 10**9 + 7
        a, b = 0, 1
        for bit in bin(n)[2:]:
            c = a * (2 * b - a) % mod
            d = (a * a + b * b) % mod
            a, b = (c, d) if bit == "0" else (d, (c + d) % mod)
        return 2 * a % mod
