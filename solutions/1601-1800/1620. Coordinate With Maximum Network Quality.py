from math import sqrt
from typing import List

class Solution:
    def bestCoordinate(self, towers: List[List[int]], radius: int) -> List[int]:
        best = -1
        coordinate = [0, 0]
        max_x = max(x for x, _, _ in towers)
        max_y = max(y for _, y, _ in towers)
        radius_squared = radius * radius
        for x in range(max_x + 1):
            for y in range(max_y + 1):
                quality = 0
                for a, b, strength in towers:
                    distance_squared = (x - a)**2 + (y - b)**2
                    if distance_squared <= radius_squared:
                        quality += int(strength / (1 + sqrt(distance_squared)))
                if quality > best:
                    best = quality
                    coordinate = [x, y]
        return coordinate
