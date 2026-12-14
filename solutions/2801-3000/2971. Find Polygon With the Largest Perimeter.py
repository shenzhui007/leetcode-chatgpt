from typing import List


class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        total = 0
        best = -1
        for side in sorted(nums):
            if total > side:
                best = total + side
            total += side
        return best
