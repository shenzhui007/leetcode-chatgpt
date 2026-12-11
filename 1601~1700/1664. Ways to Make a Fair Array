from typing import List

class Solution:
    def waysToMakeFair(self, nums: List[int]) -> int:
        remaining = [0, 0]
        prefix = [0, 0]
        for index, value in enumerate(nums):
            remaining[index % 2] += value
        fair = 0
        for index, value in enumerate(nums):
            parity = index % 2
            remaining[parity] -= value
            fair += prefix[0] + remaining[1] == prefix[1] + remaining[0]
            prefix[parity] += value
        return fair
