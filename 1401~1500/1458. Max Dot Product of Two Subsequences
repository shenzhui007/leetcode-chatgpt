from typing import List

class Solution:
    def maxDotProduct(self, nums1: List[int], nums2: List[int]) -> int:
        minus_infinity = float('-inf')
        previous = [minus_infinity] * (len(nums2) + 1)
        for a in nums1:
            current = [minus_infinity]
            for j, b in enumerate(nums2, 1):
                paired = a * b + max(0, previous[j - 1])
                current.append(max(paired, previous[j], current[-1]))
            previous = current
        return previous[-1]
