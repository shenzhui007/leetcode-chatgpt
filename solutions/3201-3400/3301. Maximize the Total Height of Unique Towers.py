from typing import List


class Solution:
    def maximumTotalSum(self, maximumHeight: List[int]) -> int:
        total = 0
        last = max(maximumHeight) + 1
        for cap in sorted(maximumHeight, reverse=True):
            last = min(last - 1, cap)
            if last <= 0:
                return -1
            total += last
        return total
