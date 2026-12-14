from typing import List


class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:
        values = sorted(nums)
        mid = len(values) // 2
        moves = 0
        for i, x in enumerate(values):
            if i <= mid and x > k:
                moves += x - k
            elif i >= mid and x < k:
                moves += k - x
        return moves
