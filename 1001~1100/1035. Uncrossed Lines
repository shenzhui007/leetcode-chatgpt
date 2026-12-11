from typing import List


class Solution:
    def maxUncrossedLines(self, nums1: List[int], nums2: List[int]) -> int:
        if len(nums1) < len(nums2):
            nums1, nums2 = nums2, nums1
        dp = [0] * (len(nums2)+1)
        for a in nums1:
            diagonal = 0
            for j, b in enumerate(nums2, 1):
                old = dp[j]
                if a == b:
                    dp[j] = diagonal + 1
                else:
                    dp[j] = max(dp[j], dp[j-1])
                diagonal = old
        return dp[-1]
