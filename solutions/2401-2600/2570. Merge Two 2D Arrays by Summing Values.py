from heapq import merge
from typing import List


class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        result = []
        for key, value in merge(nums1, nums2):
            if result and result[-1][0] == key:
                result[-1][1] += value
            else:
                result.append([key, value])
        return result
