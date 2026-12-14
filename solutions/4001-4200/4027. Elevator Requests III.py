from typing import List


class Solution:
    def elevatorRequests(self, n: int, start: int, requests: List[List[int]]) -> int:
        m = len(requests)
        full = (1 << m) - 1
        dp = [[10**18] * m for _ in range(full + 1)]
        dist = [[abs(x - y) for _, y in requests] for _, x in requests]
        for i, (t, x) in enumerate(requests):
            dp[1 << i][i] = max(t, abs(x - start))
        for mask in range(1, full):
            todo = full ^ mask
            while todo:
                bit = todo & -todo
                todo -= bit
                j = bit.bit_length() - 1
                prev = mask
                best = 10**18
                while prev:
                    last = prev & -prev
                    prev -= last
                    i = last.bit_length() - 1
                    best = min(best, dp[mask][i] + dist[j][i])
                dp[mask | bit][j] = max(best, requests[j][0])
        return min(dp[full])
