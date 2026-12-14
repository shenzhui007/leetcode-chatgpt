from typing import List


class Solution:
    def firstStableIndex(self, nums: List[int], k: int) -> int:
        from itertools import accumulate
        prefix = list(accumulate(nums, max))
        low = nums[-1]
        ans = -1
        for i in reversed(range(len(nums))):
            low = min(low, nums[i])
            if prefix[i]-low <= k:
                ans = i
        return ans
