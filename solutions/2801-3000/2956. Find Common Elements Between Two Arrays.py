from typing import List


class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        first, second = set(nums1), set(nums2)
        return [sum(x in second for x in nums1), sum(x in first for x in nums2)]
