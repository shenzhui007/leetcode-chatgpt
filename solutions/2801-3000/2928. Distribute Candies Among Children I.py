class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        ways = 0
        for first in range(min(n, limit) + 1):
            remaining = n - first
            low = max(0, remaining - limit)
            high = min(remaining, limit)
            ways += max(0, high - low + 1)
        return ways
