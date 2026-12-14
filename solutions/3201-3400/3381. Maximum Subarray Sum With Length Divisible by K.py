from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        low = [float("inf")] * k
        low[0] = total = 0
        best = float("-inf")
        for i, x in enumerate(nums, 1):
            total += x
            r = i % k
            best = max(best, total - low[r])
            low[r] = min(low[r], total)
        return best
