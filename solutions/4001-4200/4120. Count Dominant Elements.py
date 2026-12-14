from typing import List


class Solution:
    def countDominantElements(self, nums: List[int]) -> int:
        ans = 0
        for i, x in enumerate(nums):
            left = nums[i - 1] if i else x
            right = nums[i + 1] if i + 1 < len(nums) else x
            ans += 2 * x >= left + right
        return ans
