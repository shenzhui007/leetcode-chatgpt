from itertools import product

class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        mod = 10**9 + 7
        states = [p for p in product(range(3), repeat=m)
                  if all(a != b for a,b in zip(p,p[1:]))]
        compatible = [[j for j,q in enumerate(states)
                       if all(a != b for a,b in zip(p,q))] for p in states]
        dp = [1] * len(states)
        for _ in range(n-1):
            dp = [sum(dp[j] for j in options) % mod for options in compatible]
        return sum(dp) % mod
