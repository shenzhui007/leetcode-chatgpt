from typing import List


class Solution:
    def maxValue(self, nums: List[int]) -> int:
        total = gain = 0
        best = [-10**20, -10**20]
        for i, x in enumerate(nums):
            signed = -x if i % 2 else x
            total += signed
            gain = max(gain, best[i % 2] - 2 * total)
            best[0] = max(best[0], 2 * total - signed + x)
            best[1] = max(best[1], 2 * total - signed - x)
        return total + gain
