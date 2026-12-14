from typing import List


class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        gain = {}
        count = best = 0
        for x in nums:
            if x == k:
                count += 1
            else:
                gain[x] = max(gain.get(x, 0), count) + 1
                best = max(best, gain[x]-count)
        return count + best
