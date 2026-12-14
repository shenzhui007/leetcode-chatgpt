class Solution:
    def possibleStringCount(self, word: str, k: int) -> int:
        from itertools import groupby
        mod = 1000000007
        total = 1
        runs = []
        for _, group in groupby(word):
            count = sum(1 for _ in group)
            total = total * count % mod
            if len(runs) < k:
                runs.append(count)
        if len(runs) >= k:
            return total
        limit = k - len(runs)
        dp = [1] + [0] * (limit - 1)
        for count in runs:
            if count == 1:
                continue
            window = 0
            nxt = []
            for i, x in enumerate(dp):
                window += x
                if i >= count:
                    window -= dp[i - count]
                nxt.append(window % mod)
            dp = nxt
        return (total - sum(dp)) % mod
