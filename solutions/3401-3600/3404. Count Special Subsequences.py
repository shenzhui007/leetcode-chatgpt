from typing import List


class Solution:
    def numberOfSubsequences(self, nums: List[int]) -> int:
        from collections import Counter
        from math import gcd
        ratios = Counter()
        ans = 0
        for r in range(4, len(nums)-2):
            b = nums[r-2]
            for a in nums[:r-3]:
                g = gcd(a, b)
                ratios[a//g, b//g] += 1
            c = nums[r]
            for d in nums[r+2:]:
                g = gcd(d, c)
                ans += ratios[d//g, c//g]
        return ans
