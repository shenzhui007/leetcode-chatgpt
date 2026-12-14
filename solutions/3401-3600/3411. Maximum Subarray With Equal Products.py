from typing import List


class Solution:
    def maxLength(self, nums: List[int]) -> int:
        from math import gcd, lcm
        ans = 0
        for i in range(len(nums)):
            g, l, p = 0, 1, 1
            for j in range(i, len(nums)):
                x = nums[j]
                g, l, p = gcd(g, x), lcm(l, x), p*x
                if p == g*l:
                    ans = max(ans, j-i+1)
        return ans
