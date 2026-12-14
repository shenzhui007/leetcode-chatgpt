from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        stack = [0]
        ans = 0
        for x in nums:
            while stack[-1] > x:
                stack.pop()
            if x > stack[-1]:
                stack.append(x)
                ans += 1
        return ans
