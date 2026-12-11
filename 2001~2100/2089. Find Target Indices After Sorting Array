from typing import List

class Solution:
    def targetIndices(self, nums: List[int], target: int) -> List[int]:
        smaller = equal = 0
        for value in nums:
            smaller += value < target
            equal += value == target
        return list(range(smaller, smaller + equal))
