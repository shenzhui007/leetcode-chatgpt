from typing import List


class Solution:
    def countValidSelections(self, nums: List[int]) -> int:
        diff = sum(nums)
        ans = 0
        for x in nums:
            if not x:
                ans += max(0, 2 - abs(diff))
            diff -= 2 * x
        return ans
