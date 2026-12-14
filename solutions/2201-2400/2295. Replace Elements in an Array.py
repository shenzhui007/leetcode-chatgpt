from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        result = nums[:]
        positions = {value: i for i, value in enumerate(nums)}
        for before, after in operations:
            index = positions.pop(before)
            result[index] = after
            positions[after] = index
        return result
