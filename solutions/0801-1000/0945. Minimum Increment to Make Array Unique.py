from typing import List


class Solution:
    def minIncrementForUnique(self, nums: List[int]) -> int:
        next_value = moves = 0
        for value in sorted(nums):
            chosen = max(value, next_value)
            moves += chosen - value
            next_value = chosen + 1
        return moves
