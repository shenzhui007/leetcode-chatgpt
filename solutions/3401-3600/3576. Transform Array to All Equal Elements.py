from typing import List


class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        for target in (1, -1):
            prev = 1
            moves = 0
            for x in nums[:-1]:
                prev = x*prev*target
                moves += prev == -1
            if moves <= k and prev*nums[-1] == target:
                return True
        return False
