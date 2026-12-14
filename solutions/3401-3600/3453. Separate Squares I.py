from typing import List


class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        events = []
        area = 0
        for x, y, side in squares:
            events.extend([(y, side), (y+side, -side)])
            area += side*side
        width = prev = 0
        for y, change in sorted(events):
            strip = 2*width*(y-prev)
            if strip >= area:
                return prev + area/(2*width)
            area -= strip
            width += change
            prev = y
