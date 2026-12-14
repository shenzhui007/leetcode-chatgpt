from typing import List


class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
        common = set(nums1).intersection(nums2)
        if common:
            return min(common)
        a, b = min(nums1), min(nums2)
        return 10 * min(a, b) + max(a, b)
