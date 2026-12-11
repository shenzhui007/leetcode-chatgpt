from typing import List

class Solution:
    def minSkips(self, dist: List[int], speed: int, hoursBefore: int) -> int:
        limit = speed * hoursBefore
        if sum(dist) > limit:
            return -1
        n = len(dist)
        inf = float('inf')
        dp = [0] + [inf] * (n - 1)
        for i, travel in enumerate(dist[:-1]):
            for skips in range(i + 1, -1, -1):
                without = ((dp[skips] + travel + speed - 1) // speed * speed
                           if dp[skips] != inf else inf)
                with_skip = dp[skips - 1] + travel if skips else inf
                dp[skips] = min(without, with_skip)
        return next(k for k, elapsed in enumerate(dp) if elapsed + dist[-1] <= limit)
