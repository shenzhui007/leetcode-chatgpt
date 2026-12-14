from typing import List


class Solution:
    def maximumSetSize(self, nums1: List[int], nums2: List[int]) -> int:
        a, b = set(nums1), set(nums2)
        half = len(nums1) // 2
        unique = min(half, len(a - b)) + min(half, len(b - a))
        return min(2 * half, unique + len(a & b))
