from typing import List


class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        t = nums2[-1]
        extra = float("inf")
        cost = 1
        for x, y in zip(nums1, nums2):
            cost += abs(x-y)
            extra = min(extra, max(0, min(x,y)-t, t-max(x,y)))
        return cost+extra
