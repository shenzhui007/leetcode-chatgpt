from typing import List


class Solution:
    def minCost(self, nums1: List[int], nums2: List[int]) -> int:
        from collections import Counter
        diff = Counter(nums1)
        diff.subtract(nums2)
        if any(x%2 for x in diff.values()):
            return -1
        return sum(x for x in diff.values() if x > 0)//2
