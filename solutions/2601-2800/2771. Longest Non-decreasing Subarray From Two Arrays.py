from typing import List


class Solution:
    def maxNonDecreasingLength(self, nums1: List[int], nums2: List[int]) -> int:
        first = second = best = 1
        for i in range(1, len(nums1)):
            a, b = nums1[i - 1], nums2[i - 1]
            x, y = nums1[i], nums2[i]
            next_first = 1 + max(first if a <= x else 0, second if b <= x else 0)
            next_second = 1 + max(first if a <= y else 0, second if b <= y else 0)
            first, second = next_first, next_second
            best = max(best, first, second)
        return best
