from typing import List

class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        best = count = 0
        for width, height in rectangles:
            side = min(width, height)
            if side > best:
                best, count = side, 1
            elif side == best:
                count += 1
        return count
