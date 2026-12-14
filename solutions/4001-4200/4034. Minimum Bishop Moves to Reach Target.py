from typing import List


class Solution:
    def minBishopMoves(self, source: List[int], target: List[int]) -> int:
        x, y = (abs(a - b) for a, b in zip(source, target))
        if (x + y) % 2:
            return -1
        return 1 if x == y else 2
