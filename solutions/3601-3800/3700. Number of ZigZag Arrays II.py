class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        mod = 1000000007
        m = r-l
        a = [[int(i+j < m) for j in range(m)] for i in range(m)]
        v = [1]*m
        n -= 1
        while n:
            if n & 1:
                v = [sum(map(int.__mul__, row, v))%mod for row in a]
            n //= 2
            if n:
                a = [[sum(map(int.__mul__, x, y))%mod for y in a] for x in a]
        return 2*sum(v)%mod
