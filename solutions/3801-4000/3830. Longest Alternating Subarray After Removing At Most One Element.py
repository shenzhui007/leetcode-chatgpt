from typing import List


class Solution:
    def longestAlternating(self, nums: List[int]) -> int:
        up = down = prev_up = prev_down = a = b = ans = 1
        for i in range(1, len(nums)):
            x = nums[i]
            a, b = (b+1 if x > nums[i-1] else 1), (a+1 if x < nums[i-1] else 1)
            if i >= 2:
                if x > nums[i-2]:
                    a = max(a, prev_down+1)
                if x < nums[i-2]:
                    b = max(b, prev_up+1)
            prev_up, prev_down = up, down
            up = prev_down+1 if x > nums[i-1] else 1
            down = prev_up+1 if x < nums[i-1] else 1
            ans = max(ans, a, b)
        return ans
