from bisect import bisect_left
from typing import List

class Solution:
    def minAbsoluteSumDiff(self, nums1: List[int], nums2: List[int]) -> int:
        ordered = sorted(nums1)
        total = reduction = 0
        for a, b in zip(nums1, nums2):
            difference = abs(a - b)
            total += difference
            i = bisect_left(ordered, b)
            if i < len(ordered):
                reduction = max(reduction, difference - abs(ordered[i] - b))
            if i:
                reduction = max(reduction, difference - abs(ordered[i - 1] - b))
        return (total - reduction) % (10**9 + 7)
