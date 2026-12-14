from typing import List


class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        values = sorted(nums)
        left = best = 0
        for right, x in enumerate(values):
            while x - values[left] > 2 * k:
                left += 1
            best = max(best, right - left + 1)
        return best
