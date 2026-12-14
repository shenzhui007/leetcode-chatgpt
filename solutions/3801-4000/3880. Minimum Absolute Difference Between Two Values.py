from typing import List


class Solution:
    def minAbsoluteDifference(self, nums: List[int]) -> int:
        n = len(nums)
        last = [-n]*3
        ans = n
        for i, x in enumerate(nums):
            if x:
                ans = min(ans, i-last[3-x])
                last[x] = i
        return ans if ans < n else -1
