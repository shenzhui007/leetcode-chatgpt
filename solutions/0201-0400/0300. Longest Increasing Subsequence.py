from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        
        # Initialize dp array with 1's as every element is a subsequence of length 1
        dp = [1] * n
        
        # Traverse from second element of the array
        for i in range(1, n):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        # Return the maximum value in the dp array
        return max(dp)
