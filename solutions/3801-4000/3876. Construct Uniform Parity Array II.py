from typing import List


class Solution:
    def uniformArray(self, nums1: List[int]) -> bool:
        return min(nums1)%2 == 1 or all(x%2 == 0 for x in nums1)
