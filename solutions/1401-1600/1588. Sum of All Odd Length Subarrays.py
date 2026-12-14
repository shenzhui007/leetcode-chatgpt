from typing import List

class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        return sum(value * (((i + 1) * (n - i) + 1) // 2)
                   for i, value in enumerate(arr))
