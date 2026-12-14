from typing import List


class Solution:
    def smallestRangeII(self, nums: List[int], k: int) -> int:
        ordered = sorted(nums)
        best = ordered[-1] - ordered[0]
        for i in range(len(ordered) - 1):
            high = max(ordered[i] + k, ordered[-1] - k)
            low = min(ordered[0] + k, ordered[i + 1] - k)
            best = min(best, high - low)
        return best
