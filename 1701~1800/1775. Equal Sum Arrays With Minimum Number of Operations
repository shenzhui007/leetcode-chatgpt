from typing import List

class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        diff = sum(nums1) - sum(nums2)
        if diff < 0:
            nums1, nums2 = nums2, nums1
            diff = -diff
        gains = [0] * 6
        for value in nums1:
            gains[value - 1] += 1
        for value in nums2:
            gains[6 - value] += 1
        operations = 0
        for gain in range(5, 0, -1):
            if diff == 0:
                break
            used = min(gains[gain], (diff + gain - 1) // gain)
            operations += used
            diff = max(0, diff - used * gain)
        return operations if diff == 0 else -1
