from typing import List


class Solution:
    def maxDistinctElements(self, nums: List[int], k: int) -> int:
        last = float("-inf")
        ans = 0
        for x in sorted(nums):
            y = max(last+1, x-k)
            if y <= x+k:
                last = y
                ans += 1
        return ans
