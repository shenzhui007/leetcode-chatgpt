from typing import List

class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        n = len(nums)
        stack = []
        min_nums = [nums[0]] * n
        
        for i in range(1, n):
            min_nums[i] = min(min_nums[i-1], nums[i])
        
        for j in range(n-1, -1, -1):
            if nums[j] > min_nums[j]:
                while stack and stack[-1] <= min_nums[j]:
                    stack.pop()
                if stack and stack[-1] < nums[j]:
                    return True
                stack.append(nums[j])
        
        return False
