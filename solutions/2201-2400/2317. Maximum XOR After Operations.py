from typing import List

class Solution:
    def maximumXOR(self, nums: List[int]) -> int:
        result = 0
        for value in nums:
            result |= value
        return result
