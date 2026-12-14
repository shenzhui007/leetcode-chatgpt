from typing import List


class Solution:
    def minInversionCount(self, nums: List[int], k: int) -> int:
        from sortedcontainers import SortedList
        a = SortedList()
        best = k*k
        inv = 0
        for i, x in enumerate(nums):
            if i >= k:
                y = nums[i-k]
                inv -= a.bisect_left(y)
                a.remove(y)
            inv += len(a)-a.bisect_right(x)
            a.add(x)
            if len(a) == k:
                best = min(best, inv)
        return best
