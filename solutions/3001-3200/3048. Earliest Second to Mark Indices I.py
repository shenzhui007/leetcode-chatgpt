from typing import List


class Solution:
    def earliestSecondToMarkIndices(self, nums: List[int], changeIndices: List[int]) -> int:
        n, m = len(nums), len(changeIndices)

        def possible(limit):
            last = [-1] * n
            for t in range(limit):
                last[changeIndices[t] - 1] = t
            if -1 in last:
                return False

            free = 0
            for t in range(limit):
                i = changeIndices[t] - 1
                if t == last[i]:
                    if free < nums[i]:
                        return False
                    free -= nums[i]
                else:
                    free += 1
            return True

        lo, hi = n + sum(nums), m + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if possible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo if lo <= m else -1
