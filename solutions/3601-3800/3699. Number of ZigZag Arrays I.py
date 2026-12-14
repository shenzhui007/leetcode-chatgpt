class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        mod = 1000000007
        a = [1]*(r-l+1)
        for _ in range(n-1):
            s = 0
            for i, x in enumerate(a):
                a[i] = s
                s = (s+x)%mod
            a.reverse()
        return 2*sum(a)%mod
