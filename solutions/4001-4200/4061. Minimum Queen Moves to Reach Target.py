from typing import List


class Solution:
    def minQueenMoves(self, source: List[int], target: List[int]) -> int:
        x, y = (abs(a - b) for a, b in zip(source, target))
        if x == y == 0:
            return 0
        return 1 if not x or not y or x == y else 2
