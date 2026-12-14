from typing import List


class Solution:
    def maxXorSubsequences(self, nums: List[int]) -> int:
        basis = []
        for x in nums:
            for b in basis:
                x = min(x, x ^ b)
            if x:
                basis.append(x)
        ans = 0
        for b in basis:
            ans = max(ans, ans ^ b)
        return ans
