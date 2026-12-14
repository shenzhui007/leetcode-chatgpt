from typing import List

class Solution:
    def maxSum(self, nums1: List[int], nums2: List[int]) -> int:
        first = second = 0
        i = j = 0
        while i < len(nums1) and j < len(nums2):
            a, b = nums1[i], nums2[j]
            if a < b:
                first += a
                i += 1
            elif b < a:
                second += b
                j += 1
            else:
                first = second = max(first, second) + a
                i += 1
                j += 1
        while i < len(nums1):
            first += nums1[i]
            i += 1
        while j < len(nums2):
            second += nums2[j]
            j += 1
        return max(first, second) % (10**9 + 7)
