from typing import List

class Solution:
    def maximumsSplicedArray(self, nums1: List[int], nums2: List[int]) -> int:
        def gain(source, replacement):
            best = ending = 0
            for before, after in zip(source, replacement):
                ending = max(0, ending + after - before)
                best = max(best, ending)
            return best

        return max(sum(nums1) + gain(nums1, nums2), sum(nums2) + gain(nums2, nums1))
