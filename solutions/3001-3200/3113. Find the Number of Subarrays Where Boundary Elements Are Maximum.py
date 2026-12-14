from typing import List


class Solution:
    def numberOfSubarrays(self, nums: List[int]) -> int:
        stack = []
        total = 0
        for x in nums:
            while stack and stack[-1][0] < x:
                stack.pop()
            count = 1
            if stack and stack[-1][0] == x:
                count += stack.pop()[1]
            stack.append((x, count))
            total += count
        return total
