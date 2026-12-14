from typing import List


class Solution:
    def largestSquareArea(self, bottomLeft: List[List[int]], topRight: List[List[int]]) -> int:
        best = 0
        for i, (x1, y1) in enumerate(bottomLeft):
            x2, y2 = topRight[i]
            for j in range(i):
                a, b = bottomLeft[j]
                c, d = topRight[j]
                width = min(x2, c) - max(x1, a)
                if width > best:
                    height = min(y2, d) - max(y1, b)
                    best = max(best, min(width, height))
        return best * best
