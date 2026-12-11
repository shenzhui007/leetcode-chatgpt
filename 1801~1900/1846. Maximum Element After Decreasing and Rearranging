from typing import List

class Solution:
    def maximumElementAfterDecrementingAndRearranging(self, arr: List[int]) -> int:
        previous = 0
        for value in sorted(arr):
            previous = min(value, previous + 1)
        return previous
