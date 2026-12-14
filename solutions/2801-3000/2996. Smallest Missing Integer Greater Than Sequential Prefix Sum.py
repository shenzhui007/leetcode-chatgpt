from typing import List


class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        candidate = nums[0]
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1] + 1:
                break
            candidate += nums[i]
        seen = set(nums)
        while candidate in seen:
            candidate += 1
        return candidate
