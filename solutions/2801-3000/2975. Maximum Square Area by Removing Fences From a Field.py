from itertools import combinations
from typing import List


class Solution:
    def maximizeSquareArea(self, m: int, n: int, hFences: List[int], vFences: List[int]) -> int:
        heights = {abs(a - b) for a, b in combinations([1, *hFences, m], 2)}
        side = 0
        for a, b in combinations([1, *vFences, n], 2):
            width = abs(a - b)
            if width in heights:
                side = max(side, width)
        return side * side % 1_000_000_007 if side else -1
