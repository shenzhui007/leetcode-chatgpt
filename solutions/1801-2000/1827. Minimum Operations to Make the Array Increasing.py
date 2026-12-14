from typing import List

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        previous = total = 0
        for value in nums:
            current = max(value, previous + 1)
            total += current - value
            previous = current
        return total
