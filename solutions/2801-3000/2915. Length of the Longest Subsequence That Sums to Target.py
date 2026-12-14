from typing import List


class Solution:
    def lengthOfLongestSubsequence(self, nums: List[int], target: int) -> int:
        best = [0] + [-1] * target
        for x in nums:
            for total in range(target, x - 1, -1):
                if best[total - x] >= 0:
                    best[total] = max(best[total], best[total - x] + 1)
        return best[target]
