from typing import List


class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # Longest nondecreasing subsequence ending in each possible value.
        best = [0] * 4
        for value in nums:
            best[value] = 1 + max(best[:value + 1])
        return len(nums) - max(best)
