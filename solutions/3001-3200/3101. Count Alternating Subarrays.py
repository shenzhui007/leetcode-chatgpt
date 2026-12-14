from typing import List


class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        run = total = 1
        for i in range(1, len(nums)):
            run = run + 1 if nums[i] != nums[i - 1] else 1
            total += run
        return total
