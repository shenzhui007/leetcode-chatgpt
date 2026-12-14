from typing import List


class Solution:
    def rectangleArea(self, rectangles: List[List[int]]) -> int:
        xs = sorted({x for x1, y1, x2, y2 in rectangles for x in (x1, x2)})
        area = 0
        for left, right in zip(xs, xs[1:]):
            intervals = sorted(
                (y1, y2) for x1, y1, x2, y2 in rectangles
                if x1 <= left and right <= x2
            )
            covered = 0
            end = -1
            for start, stop in intervals:
                if stop > end:
                    covered += stop - max(start, end)
                    end = stop
            area += (right - left) * covered
        return area % (10**9 + 7)
