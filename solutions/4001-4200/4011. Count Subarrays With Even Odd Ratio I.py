from typing import List


class Solution:
    def countRatioSubarrays(self, nums: List[int], a: int, b: int) -> int:
        ans = 0
        for i in range(len(nums)):
            score = 0
            for j in range(i, len(nums)):
                score += b if nums[j] % 2 == 0 else -a
                ans += score <= 0
        return ans
