from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)
        left, right, curr_sum, res = 0, 0, 0, n + 1
        
        while right < n:
            curr_sum += nums[right]
            
            while curr_sum >= target:
                res = min(res, right - left + 1)
                curr_sum -= nums[left]
                left += 1
            
            right += 1
        
        return res if res <= n else 0
