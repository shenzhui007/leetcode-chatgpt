from typing import List


class Solution:
    def maxValidPairSum(self, nums: List[int], k: int) -> int:
        best = ans = 0
        for j in range(k, len(nums)):
            best = max(best, nums[j-k])
            ans = max(ans, best+nums[j])
        return ans
