class Solution:
    def countGoodArrays(self, n: int, m: int, k: int) -> int:
        mod = 1000000007
        a = b = 1
        for i in range(1, k+1):
            a = a * (n-i) % mod
            b = b * i % mod
        return a * pow(b, -1, mod) * m * pow(m-1, n-1-k, mod) % mod
