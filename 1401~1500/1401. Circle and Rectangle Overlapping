class Solution:
    def checkOverlap(self, radius: int, xCenter: int, yCenter: int,
                     x1: int, y1: int, x2: int, y2: int) -> bool:
        dx = max(x1 - xCenter, 0, xCenter - x2)
        dy = max(y1 - yCenter, 0, yCenter - y2)
        return dx * dx + dy * dy <= radius * radius
