from typing import List


class Solution:
    def minOperations(self, nums: List[int], locked: List[int], k: int) -> int:
        from bisect import bisect_left
        seen = []
        swaps = unlock = peak = 0
        for i, x in enumerate(nums):
            peak = max(peak, x)
            unlock += locked[i] and (x != i + 1 or peak != x)
            j = bisect_left(seen, x)
            swaps += i - j
            seen.insert(j, x)
        return swaps + unlock if unlock <= k else -1
