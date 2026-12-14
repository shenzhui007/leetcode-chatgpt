from typing import List


class Solution:
    def minimumAddedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        source, target = sorted(nums1), sorted(nums2)
        # At most two numbers can precede the first retained element.
        for first in (2, 1, 0):
            shift = target[0] - source[first]
            j = 0
            for i in range(first, len(source)):
                if source[i] + shift == target[j]:
                    j += 1
                    if j == len(target):
                        return shift
