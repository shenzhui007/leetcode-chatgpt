from typing import List


class Solution:
    def maximumScore(self, grid: List[List[int]]) -> int:
        from itertools import accumulate
        n = len(grid)
        heights = range(n + 1)
        dp = [[0 if a == 0 else -1] * (n + 1) for a in heights]
        for col in zip(*grid):
            sums = list(accumulate(col, initial=0))
            nxt = []
            for mid in heights:
                left = [dp[a][mid] for a in heights]
                gains = [max(0, value - sums[mid]) for value in sums]
                baseline = max(v + g for v, g in zip(left, gains) if v >= 0)
                peak = max(left)
                nxt.append([max(baseline, peak + g) for g in gains])
            dp = nxt
        return max(row[0] for row in dp)
