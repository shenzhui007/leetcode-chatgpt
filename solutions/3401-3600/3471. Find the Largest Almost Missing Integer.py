from typing import List


class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        from collections import Counter
        if k == len(nums):
            return max(nums)
        counts = Counter(nums)
        candidates = nums if k == 1 else [nums[0], nums[-1]]
        return max((x for x in candidates if counts[x] == 1), default=-1)
