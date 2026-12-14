from typing import List


class Solution:
    def minCost(self, source: str, target: str, rules: List[List[str]], costs: List[int]) -> int:
        import re
        by = {}
        for (a, b), c in zip(rules, costs):
            by.setdefault(b[0], []).append((b, re.compile(a.replace("*", ".")), c+a.count("*")))
        n = len(source)
        dp = [float("inf")]*(n+1)
        dp[0] = 0
        for i, x in enumerate(target):
            if source[i] == x:
                dp[i+1] = min(dp[i+1], dp[i])
            for b, pat, cost in by.get(x, ()):
                if target.startswith(b, i) and pat.match(source, i):
                    j = i+len(b)
                    dp[j] = min(dp[j], dp[i]+cost)
        return dp[n] if dp[n] < float("inf") else -1
