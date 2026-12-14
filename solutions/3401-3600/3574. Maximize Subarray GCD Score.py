from typing import List


class Solution:
    def maxGCDScore(self, nums: List[int], k: int) -> int:
        from math import gcd
        ans = 0
        for i in range(len(nums)):
            g = count = 0
            low = float("inf")
            for j in range(i, len(nums)):
                x = nums[j]
                g = gcd(g, x)
                bit = x & -x
                if bit < low:
                    low, count = bit, 0
                count += bit == low
                ans = max(ans, g*(j-i+1)*(1 + (count <= k)))
        return ans
