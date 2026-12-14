from typing import List


class Solution:
    def shadowPairs(self, nums: List[int]) -> int:
        stack = []
        ans = 0
        for x in nums:
            while stack and stack[-1][0] > x:
                stack.pop()
            equal = stack[-1][1] if stack and stack[-1][0] == x else 0
            ans += len(stack) - equal
            stack.append((x, equal + 1))
        return ans
