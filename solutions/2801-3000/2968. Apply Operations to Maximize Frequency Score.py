from typing import List


class Solution:
    def maxFrequencyScore(self, nums: List[int], k: int) -> int:
        values = sorted(nums)
        left = cost = best = 0
        for right, x in enumerate(values):
            # Maintain the sum of absolute deviations from a window median.
            cost += x - values[(left + right) // 2]
            while cost > k:
                cost -= values[(left + right + 1) // 2] - values[left]
                left += 1
            best = max(best, right - left + 1)
        return best
