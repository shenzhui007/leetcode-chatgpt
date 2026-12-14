from functools import reduce
from operator import xor
from typing import List

class Solution:
    def getMaximumXor(self, nums: List[int], maximumBit: int) -> List[int]:
        mask = (1 << maximumBit) - 1
        total = reduce(xor, nums, 0)
        answer = []
        for value in reversed(nums):
            answer.append(mask ^ total)
            total ^= value
        return answer
