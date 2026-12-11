from typing import List

class Solution:
    def validSubarraySize(self, nums: List[int], threshold: int) -> int:
        stack = []
        for right in range(len(nums) + 1):
            while stack and (right == len(nums) or nums[stack[-1]] > nums[right]):
                minimum = nums[stack.pop()]
                left = stack[-1] if stack else -1
                width = right - left - 1
                if minimum * width > threshold:
                    return width
            stack.append(right)
        return -1
