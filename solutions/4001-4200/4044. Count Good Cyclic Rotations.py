from typing import List


class Solution:
    def countGoodRotations(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        half = sum(nums[:n // 2])
        ans = 0
        for i, x in enumerate(nums):
            ans += 2 * half > total
            half += nums[(i + n // 2) % n] - x
        return ans
