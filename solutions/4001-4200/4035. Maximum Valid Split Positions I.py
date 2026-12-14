from typing import List


class Solution:
    def maxValidSplits(self, nums: List[int]) -> int:
        from math import gcd
        def score(a):
            g = gcd(*a)
            left = right = 0
            i, j = 0, len(a)
            while left != g:
                left = gcd(left, a[i])
                i += 1
            while right != g:
                j -= 1
                right = gcd(right, a[j])
            return max(0, j - i + 1)

        best = score(nums)
        for i in range(len(nums)):
            best = max(best, score(nums[:i] + nums[i + 1:]))
        return best
