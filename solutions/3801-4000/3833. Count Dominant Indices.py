from typing import List


class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        ans = total = 0
        for i, x in enumerate(reversed(nums)):
            ans += x*i > total
            total += x
        return ans
