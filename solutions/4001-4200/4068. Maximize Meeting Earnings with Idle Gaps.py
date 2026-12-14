from typing import List


class Solution:
    def maxEarnings(self, meetings: List[List[int]]) -> int:
        from bisect import bisect_right
        ends = []
        dp = [-10**30]
        ans = -10**30
        for a, b, value in sorted(meetings, key=lambda row: row[1]):
            score = value + max(0, a + dp[bisect_right(ends, a)])
            ans = max(ans, score)
            dp.append(max(dp[-1], score - b))
            ends.append(b)
        return ans
