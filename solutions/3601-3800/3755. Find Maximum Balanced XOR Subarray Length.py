from typing import List


class Solution:
    def maxBalancedSubarray(self, nums: List[int]) -> int:
        first = {(0, 0): 0}
        ans = x = d = 0
        for i, v in enumerate(nums, 1):
            x ^= v
            d += 1 if v%2 else -1
            ans = max(ans, i-first.setdefault((x, d), i))
        return ans
