from typing import List


class Solution:
    def maxFixedPoints(self, nums: List[int]) -> int:
        from bisect import bisect_left
        tails = []
        for _, x in sorted((i-x, x) for i, x in enumerate(nums) if i >= x):
            j = bisect_left(tails, x)
            if j == len(tails):
                tails.append(x)
            else:
                tails[j] = x
        return len(tails)
