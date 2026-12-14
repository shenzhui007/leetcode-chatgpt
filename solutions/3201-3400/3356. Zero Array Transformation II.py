from typing import List


class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        delta = [0] * (len(nums) + 1)
        active = used = 0
        for i, x in enumerate(nums):
            active += delta[i]
            while active < x:
                if used == len(queries):
                    return -1
                l, r, v = queries[used]
                used += 1
                if r < i:
                    continue
                if l <= i:
                    active += v
                else:
                    delta[l] += v
                delta[r+1] -= v
        return used
