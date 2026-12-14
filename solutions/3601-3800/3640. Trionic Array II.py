from typing import List


class Solution:
    def maxSumTrionic(self, nums: List[int]) -> int:
        neg = float("-inf")
        up = down = last = ans = neg
        for a, b in zip(nums, nums[1:]):
            if a < b:
                last = max(last, down)+b
                up = max(up, a)+b
                down = neg
            elif a > b:
                down = max(down, up)+b
                up = last = neg
            else:
                up = down = last = neg
            ans = max(ans, last)
        return ans
