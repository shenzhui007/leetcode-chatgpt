from typing import List


class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        values = set()
        best = abs(nums[0] - k)
        for x in nums:
            values = {v | x for v in values} | {x}
            for v in values:
                best = min(best, abs(v - k))
        return best
