from typing import List


class Solution:
    def countWays(self, ranges: List[List[int]]) -> int:
        groups = 0
        end = -1
        for left, right in sorted(ranges):
            if left > end:
                groups += 1
            end = max(end, right)
        return pow(2, groups, 1_000_000_007)
