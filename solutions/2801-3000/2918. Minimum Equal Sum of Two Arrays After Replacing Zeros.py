from typing import List


class Solution:
    def minSum(self, nums1: List[int], nums2: List[int]) -> int:
        zeros1, zeros2 = nums1.count(0), nums2.count(0)
        first = sum(nums1) + zeros1
        second = sum(nums2) + zeros2
        if (first < second and not zeros1) or (second < first and not zeros2):
            return -1
        return max(first, second)
