from typing import List


class Solution:
    def maximumPossibleSize(self, nums: List[int]) -> int:
        best = nums[0]
        ans = 0
        for x in nums:
            if x >= best:
                ans += 1
                best = x
        return ans
