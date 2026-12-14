from collections import Counter
from typing import List


class Solution:
    def countSubMultisets(self, nums: List[int], l: int, r: int) -> int:
        mod = 10**9 + 7
        counts = Counter(nums)
        ways = [0] * (r + 1)
        ways[0] = counts.pop(0, 0) + 1
        limit = 0
        for value, count in counts.items():
            limit = min(r, limit + value * count)
            # First allow any number of copies, then exclude count + 1 or more.
            for total in range(value, limit + 1):
                ways[total] = (ways[total] + ways[total - value]) % mod
            excess = value * (count + 1)
            for total in range(limit, excess - 1, -1):
                ways[total] = (ways[total] - ways[total - excess]) % mod
        return sum(ways[l:]) % mod
