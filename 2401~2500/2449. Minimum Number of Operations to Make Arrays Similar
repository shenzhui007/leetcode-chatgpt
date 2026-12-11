from typing import List

class Solution:
    def makeSimilar(self, nums: List[int], target: List[int]) -> int:
        source = sorted(nums, key=lambda value: (value % 2, value))
        destination = sorted(target, key=lambda value: (value % 2, value))
        return sum(max(0, a - b) for a, b in zip(source, destination)) // 2
