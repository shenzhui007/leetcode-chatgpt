from typing import List


class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        if k == 0:
            return len(nums)
        limit = sorted(nums)[-k]
        return sum(x < limit for x in nums)
