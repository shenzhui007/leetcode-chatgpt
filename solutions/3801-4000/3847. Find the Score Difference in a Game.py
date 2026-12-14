from typing import List


class Solution:
    def scoreDifference(self, nums: List[int]) -> int:
        sign = 1
        ans = 0
        for i, x in enumerate(nums, 1):
            if bool(x%2) != (i%6 == 0):
                sign = -sign
            ans += sign*x
        return ans
