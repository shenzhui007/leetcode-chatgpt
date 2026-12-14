from typing import List


class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        from itertools import accumulate
        p = list(accumulate(nums, initial=0))
        return min((p[j]-p[i] for j in range(l, len(p))
                    for i in range(max(0, j-r), j-l+1) if p[j] > p[i]), default=-1)
