from typing import List


class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        for axis in (0, 1):
            end = -1
            groups = 0
            for rect in sorted(rectangles, key=lambda r: r[axis]):
                if rect[axis] >= end:
                    groups += 1
                end = max(end, rect[axis+2])
            if groups >= 3:
                return True
        return False
