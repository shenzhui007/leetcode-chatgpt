from typing import List

class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        total = answer = 0
        for length, value in enumerate(nums, 1):
            total += value
            answer = max(answer, (total + length - 1) // length)
        return answer
