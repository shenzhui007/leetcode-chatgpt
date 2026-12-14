class Solution:
    def minimumBeautifulSubstrings(self, s: str) -> int:
        n = len(s)
        powers = set()
        p = 1
        while p < 1 << n:
            powers.add(p)
            p *= 5

        dp = [0] + [n + 1] * n
        for i in range(n):
            if s[i] == '0' or dp[i] > n:
                continue
            value = 0
            for j in range(i, n):
                value = 2 * value + int(s[j])
                if value in powers:
                    dp[j + 1] = min(dp[j + 1], dp[i] + 1)
        return dp[n] if dp[n] <= n else -1
