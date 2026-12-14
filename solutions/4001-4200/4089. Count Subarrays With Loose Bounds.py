from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], minK: int, maxK: int) -> int:
        ans = run = 0
        for x in nums:
            run = run + 1 if minK <= x <= maxK else 0
            ans += run
        return ans
