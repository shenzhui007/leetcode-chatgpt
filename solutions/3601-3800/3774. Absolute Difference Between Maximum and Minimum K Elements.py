from typing import List


class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        a = sorted(nums)
        return sum(a[-k:])-sum(a[:k])
