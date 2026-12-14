from typing import List


class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        free, used = 0, -1
        prev = 0
        for x, c in zip(nums, s):
            best = max(free, used)
            if c == "1":
                free, used = free+prev, best+x
            else:
                free, used = best, -1
            prev = x
        return max(free, used)
