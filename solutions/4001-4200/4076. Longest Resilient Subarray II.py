from typing import List


class Solution:
    def resilientSubarray(self, nums: List[int], k: int) -> int:
        from itertools import groupby
        from math import gcd
        best = 0
        for r, group in groupby(nums, key=lambda x: x % k):
            length = sum(1 for _ in group)
            step = k // gcd(r, k)
            best = max(best, length - (length - 1) % step)
        return best
