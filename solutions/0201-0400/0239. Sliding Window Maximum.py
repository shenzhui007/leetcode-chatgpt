from typing import List
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        if n == 0 or k == 0:
            return []
        
        if k == 1:
            return nums
        
        result = []
        q = deque()
        
        for i in range(n):
            # Remove the index which is out of the window
            if q and q[0] == i - k:
                q.popleft()
                
            # Remove the indices whose elements are smaller than current element
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            
            # Append the current index
            q.append(i)
            
            # Append the maximum element in the current window to the result
            if i >= k - 1:
                result.append(nums[q[0]])
                
        return result
