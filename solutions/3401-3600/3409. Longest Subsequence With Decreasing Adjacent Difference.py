from typing import List


class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        limit = max(nums)
        dp = {}
        for x in nums:
            row = dp.get(x, [1] * limit).copy()
            for y, prev in dp.items():
                d = abs(x-y)
                row[d] = max(row[d], prev[d]+1)
            for d in range(limit-2, -1, -1):
                if row[d] < row[d+1]:
                    row[d] = row[d+1]
            dp[x] = row
        return max(row[0] for row in dp.values())
