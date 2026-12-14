from typing import List

class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n = len(nums)
        s = sum(nums)
        F = sum(i * nums[i] for i in range(n))
        max_F = F
        
        for k in range(1, n):
            F += s - n * nums[n - k]
            max_F = max(max_F, F)
        
        return max_F
