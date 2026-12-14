from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        right = [1]*n+[0]
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                right[i] += right[i+1]
        left = ans = 0
        for i in range(n):
            r = right[i+1]
            if i and i+1 < n and nums[i-1] > nums[i+1]:
                ans = max(ans, 1+max(left, r))
            else:
                ans = max(ans, left+1+r)
            left = left+1 if i and nums[i-1] <= nums[i] else 1
        return ans
