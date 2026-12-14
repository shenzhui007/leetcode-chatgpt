from typing import List


class Solution:
    def countArrays(self, original: List[int], bounds: List[List[int]]) -> int:
        lo = max(a-x for x, (a, b) in zip(original, bounds))
        hi = min(b-x for x, (a, b) in zip(original, bounds))
        return max(0, hi-lo+1)
