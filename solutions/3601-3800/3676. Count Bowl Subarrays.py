from typing import List


class Solution:
    def bowlSubarrays(self, nums: List[int]) -> int:
        stack = []
        ans = 1-len(nums)
        for x in nums:
            while stack and stack[-1] < x:
                stack.pop()
                ans += 1
            ans += bool(stack)
            stack.append(x)
        return ans
