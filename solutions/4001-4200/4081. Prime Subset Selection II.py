from typing import List


class Solution:
    def maxPrimeSubset(self, n: int, s: int) -> List[int]:
        dp = [None] * (s + 1)
        dp[0] = []
        for p in range(min(n, s), 1, -1):
            if any(p % d == 0 for d in range(2, int(p**0.5) + 1)):
                continue
            for t in range(s, p - 1, -1):
                rest = dp[t - p]
                if rest is not None and (dp[t] is None or len(rest) < len(dp[t])):
                    dp[t] = [p] + rest
        return next(a for a in reversed(dp) if a is not None)
