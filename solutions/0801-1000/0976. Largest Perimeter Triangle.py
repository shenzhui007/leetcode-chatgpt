from typing import List


class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        sides = sorted(nums, reverse=True)
        for i in range(len(sides) - 2):
            a, b, c = sides[i:i + 3]
            if b + c > a:
                return a + b + c
        return 0
