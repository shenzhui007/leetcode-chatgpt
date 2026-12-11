from itertools import accumulate
from typing import List

class Solution:
    def waysToSplit(self, nums: List[int]) -> int:
        prefix = list(accumulate(nums))
        n = len(nums)
        lower = upper = 1
        total = 0
        for left in range(n - 2):
            lower = max(lower, left + 1)
            while lower < n - 1 and prefix[lower] < 2 * prefix[left]:
                lower += 1
            upper = max(upper, lower)
            while upper < n - 1 and 2 * prefix[upper] <= prefix[-1] + prefix[left]:
                upper += 1
            total += upper - lower
        return total % (10**9 + 7)
