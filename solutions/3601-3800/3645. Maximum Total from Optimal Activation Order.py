from typing import List


class Solution:
    def maxTotal(self, value: List[int], limit: List[int]) -> int:
        from collections import defaultdict
        groups = defaultdict(list)
        for x, cap in zip(value, limit):
            groups[cap].append(x)
        return sum(sum(sorted(g)[-cap:]) for cap, g in groups.items())
