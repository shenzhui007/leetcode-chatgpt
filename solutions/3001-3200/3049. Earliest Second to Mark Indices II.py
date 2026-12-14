from heapq import heappop, heappush
from typing import List


class Solution:
    def earliestSecondToMarkIndices(self, nums: List[int], changeIndices: List[int]) -> int:
        n, m = len(nums), len(changeIndices)
        work = n + sum(nums)
        first = [-1] * n
        for t in range(m - 1, -1, -1):
            first[changeIndices[t] - 1] = t

        def possible(limit):
            savings = []
            for t in range(limit - 1, -1, -1):
                i = changeIndices[t] - 1
                if first[i] == t and nums[i] > 1:
                    heappush(savings, nums[i] - 1)
                    # Each chosen reset needs one later second for a mark.
                    if 2 * len(savings) > limit - t:
                        heappop(savings)
            return work - sum(savings) <= limit

        lo, hi = n, m + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if possible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo if lo <= m else -1
