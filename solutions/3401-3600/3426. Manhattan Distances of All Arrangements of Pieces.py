class Solution:
    def distanceSum(self, m: int, n: int, k: int) -> int:
        mod = 1000000007
        a = b = 1
        for i in range(1, k-1):
            a = a * (m*n-1-i) % mod
            b = b * i % mod
        pairs = m*n*(n*(m*m-1) + m*(n*n-1)) // 6
        return pairs * a * pow(b, -1, mod) % mod
