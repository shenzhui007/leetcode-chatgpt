from typing import List


class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        delta = [0] * (len(nums) + 1)
        for l, r in queries:
            delta[l] += 1
            delta[r+1] -= 1
        active = 0
        for i, x in enumerate(nums):
            active += delta[i]
            if active < x:
                return False
        return True
