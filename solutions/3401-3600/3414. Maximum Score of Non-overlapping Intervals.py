from typing import List


class Solution:
    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:
        from bisect import bisect_left
        ends = []
        dp = [[(0, [])] * 5]
        for b, a, i, w in sorted((b, a, i, w) for i, (a, b, w) in enumerate(intervals)):
            prev = dp[bisect_left(ends, a)]
            row = dp[-1].copy()
            for j in range(1, 5):
                cost, ids = prev[j-1]
                row[j] = min(row[j], (cost-w, sorted(ids + [i])))
            dp.append(row)
            ends.append(b)
        return dp[-1][4][1]
