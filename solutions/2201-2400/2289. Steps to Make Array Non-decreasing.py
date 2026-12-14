from typing import List

class Solution:
    def totalSteps(self, nums: List[int]) -> int:
        stack = []
        answer = 0
        for value in nums:
            delay = 0
            while stack and stack[-1][0] <= value:
                _, rounds = stack.pop()
                delay = max(delay, rounds)
            removed_at = delay + 1 if stack else 0
            stack.append((value, removed_at))
            answer = max(answer, removed_at)
        return answer
