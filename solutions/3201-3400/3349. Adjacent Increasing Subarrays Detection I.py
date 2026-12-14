from typing import List


class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        prev = cur = best = 0
        for i, x in enumerate(nums):
            if i and x <= nums[i-1]:
                prev, cur = cur, 0
            cur += 1
            best = max(best, cur // 2, min(prev, cur))
        return best >= k
