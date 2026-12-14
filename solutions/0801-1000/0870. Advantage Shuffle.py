from typing import List


class Solution:
    def advantageCount(self, nums1: List[int], nums2: List[int]) -> List[int]:
        ordered = sorted(nums1)
        result = [0] * len(nums1)
        left, right = 0, len(nums1) - 1
        for i in sorted(range(len(nums2)), key=lambda i: nums2[i], reverse=True):
            if ordered[right] > nums2[i]:
                result[i] = ordered[right]
                right -= 1
            else:
                result[i] = ordered[left]
                left += 1
        return result
