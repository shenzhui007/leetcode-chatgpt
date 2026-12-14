from typing import List

class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        positive, negative = 0, 0
        for value in nums:
            positive, negative = max(positive, negative + value), max(negative, positive - value)
        return positive
