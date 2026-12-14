from typing import List


class Solution:
    def maxIncreasingGroups(self, usageLimits: List[int]) -> int:
        groups = spare = 0
        for limit in sorted(usageLimits):
            spare += limit
            # One new distinct value can increase the group count by at most one.
            if spare >= groups + 1:
                groups += 1
                spare -= groups
        return groups
