from typing import List


class Solution:
    def minMirrorPairDistance(self, nums: List[int]) -> int:
        last = {}
        ans = len(nums)
        for i, x in enumerate(nums):
            if x in last:
                ans = min(ans, i-last[x])
            last[int(str(x)[::-1])] = i
        return ans if ans < len(nums) else -1
