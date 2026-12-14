class Solution:
    def countValidSequences(self, n: int, k: int) -> int:
        mod = 1000000007

        def choose(a, b):
            p = q = 1
            for i in range(1, min(b, a-b)+1):
                p = p*(a+1-i)%mod
                q = q*i%mod
            return p*pow(q, -1, mod)%mod

        odd = 0 if (n-k)%2 else choose((n+k)//2-1, k-1)
        return (choose(n-1, k-1)-odd)%mod
