from itertools import accumulate
from typing import List

class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        prefix = [0] + list(accumulate(nums))
        stack = []
        best = 0
        for right in range(len(nums) + 1):
            while stack and (right == len(nums) or nums[stack[-1]] >= nums[right]):
                i = stack.pop()
                left = stack[-1] + 1 if stack else 0
                best = max(best, nums[i] * (prefix[right] - prefix[left]))
            stack.append(right)
        return best % (10**9 + 7)
