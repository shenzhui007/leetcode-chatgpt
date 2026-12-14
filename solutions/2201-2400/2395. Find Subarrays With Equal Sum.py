from typing import List

class Solution:
    def findSubarrays(self, nums: List[int]) -> bool:
        seen = set()
        for i in range(1, len(nums)):
            total = nums[i - 1] + nums[i]
            if total in seen:
                return True
            seen.add(total)
        return False
