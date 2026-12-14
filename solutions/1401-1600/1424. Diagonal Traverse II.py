from collections import defaultdict
from typing import List

class Solution:
    def findDiagonalOrder(self, nums: List[List[int]]) -> List[int]:
        diagonals = defaultdict(list)
        for row in range(len(nums) - 1, -1, -1):
            for col, value in enumerate(nums[row]):
                diagonals[row + col].append(value)
        return [value for key in range(len(diagonals)) for value in diagonals[key]]
